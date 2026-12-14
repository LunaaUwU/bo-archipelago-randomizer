using BepInEx;
using BepInEx.Logging;
using FMOD.Studio;
using HarmonyLib;
using System;
using System.Linq;
using System.Reflection;
using UnityEngine;

namespace BoRandomizer;

[BepInPlugin(PluginGuid, PluginName, PluginVersion)]
public class Plugin : BaseUnityPlugin
{
    private const string PluginGuid = "zorrita.bo.randomizer";
    private const string PluginName = "Archipelago Randomizer";
    private const string PluginVersion = "0.0.1";
    internal static ManualLogSource Log;
    public static Plugin Instance = null!;

    private void Awake()
    {
        Instance = this;
        Log = Logger;

        try
        {
            Harmony h = new Harmony(PluginGuid);
            PatchAssemblySafely(h);
            Log.LogInfo($"{PluginName} {PluginVersion} loaded.");
            DumpPatchState(h);
        }
        catch (Exception e)
        {
            Log.LogError($"[DataExporter] Failed to patch: {e}");
        }

        Instance = this;
        DontDestroyOnLoad(gameObject);

        ArchipelagoClient.Connect("localhost", "38281", "Luna");
    }

    private void Update()
    {
        if (!ArchipelagoClient.IsConnected())
            return;

        if (ArchipelagoClient._itemQueue.IsEmpty)
            return;

        if (GameManager.Instance.Player == null)
            return;

        if (ArchipelagoClient._itemQueue.TryDequeue(out string itemName))
        {
            Log.LogInfo($"Processing queued item: {itemName}");
            ItemProcessor.ProcessItem(itemName);
        }
    }

    [HarmonyPatch(typeof(Narrator), nameof(Narrator.AfterNarration))]
    [HarmonyPostfix]
    static void InterceptAbilityUnlock(Narrator.NarratorState ___currentState)
    {
        if (!ArchipelagoClient.IsConnected())
            return;

        if (___currentState == Narrator.NarratorState.Staff)
        {
            ArchipelagoClient.SendLocationCheck(1);
            GameManager.Instance.abilityManager.CanAttack = ArchipelagoClient.HasReceivedItem("equinox_staff");
        }
    }

    [HarmonyPatch(typeof(Kodamas), nameof(Kodamas.PickKodama))]
    [HarmonyPrefix]
    static bool PickKodama(Kodamas __instance, ref SaveGameObject ___saveGameObject, ref NewPlayer ___player, ref bool ___active,
                                ref LinkedMapIcon ___linkedMapIcon, ref Animator ___animator, ref ParticleSystem ___particle,
                                ref GameObject ___uiIndicator, ref EventInstance ___kodamaIdleInstance)
    {
        if (!ArchipelagoClient.IsConnected())
            return true;

        string kodamaId = "";
        if (___saveGameObject != null)
            kodamaId = ___saveGameObject.LegacySavedID;
        Log.LogInfo($"Kodama with Id {kodamaId} collected");

        if (kodamaId == "Intro New kodamaCBF Intro975.255668.958070" && !___active)
        {
            ___player.PickingKodama = true;
            if(___linkedMapIcon != null)
                ___linkedMapIcon.DisableLinkedIcon();
            ___animator.cullingMode = AnimatorCullingMode.AlwaysAnimate;
            ___active = true;
            ___particle.Stop();
            ___player.animator.SetTrigger("PickKodama");
            ___animator.Play("kodamaPulling");
            ___player.ResetVelocity();
            ___uiIndicator.SetActive(false);
            SFX.StopAndReleaseInstanceFadeOut(___kodamaIdleInstance);

            ArchipelagoClient.SendLocationCheck(2);
            return false;
        }
        return true;
    }

    [HarmonyPatch(typeof(AsahiIntro), nameof(AsahiIntro.Crafting))]
    [HarmonyPostfix]
    static void UpgradeStaff(AsahiIntro __instance)
    {
        if (!ArchipelagoClient.IsConnected())
            return;
        ArchipelagoClient.SendVictory();
    }

    private static void PatchAssemblySafely(Harmony harmony)
    {
        Type[] patchTypes = AccessTools.GetTypesFromAssembly(
                Assembly.GetExecutingAssembly()
            )
            .Where(type => type.GetCustomAttributes(
                typeof(HarmonyPatch),
                true
            ).Length > 0)
            .OrderBy(type => type.FullName, StringComparer.Ordinal)
            .ToArray();

        int patchedTypeCount = 0;
        int failedTypeCount = 0;
        foreach (Type patchType in patchTypes)
        {
            try
            {
                harmony.CreateClassProcessor(patchType).Patch();
                patchedTypeCount++;
            }
            catch (Exception ex)
            {
                failedTypeCount++;
                Log?.LogError(
                    "[DataExporter] Harmony patch group failed: " +
                    patchType.FullName + ": " + ex
                );
            }
        }

        if (failedTypeCount > 0)
        {
            Log?.LogError(
                "[DataExporter] Loaded " + patchedTypeCount +
                " Harmony patch groups, but " + failedTypeCount +
                " failed. Features from the failed groups are disabled; " +
                "remaining patch groups were still applied."
            );
        }
        else
        {
            Log?.LogInfo(
                "[DataExporter] Loaded all " + patchedTypeCount +
                " Harmony patch groups."
            );
        }
    }

    static void DumpPatchState(Harmony h)
    {
        foreach (var m in h.GetPatchedMethods().ToList())
        {
            var info = Harmony.GetPatchInfo(m);
            if (info == null || info.Owners == null) continue;
            if (!info.Owners.Contains(PluginGuid)) continue;

            var pre = info.Prefixes?.Count ?? 0;
            var post = info.Postfixes?.Count ?? 0;
            var tr = info.Transpilers?.Count ?? 0;
            Log.LogInfo($"[Harmony] Patched: {m.DeclaringType?.FullName}.{m.Name}  (prefixes={pre}, postfixes={post}, transpilers={tr})");
        }

        if (!Harmony.HasAnyPatches(PluginGuid))
            Log.LogError("[Harmony] No patches registered for our ID!");
    }

    //[HarmonyPatch(typeof(NewPlayer), nameod(NewPlayer.Start))]
    //[HarmonyPostfix]
    //static void EarlyAbilities()
    //{
    //    if (!GameManager.Instance.abilityManager.CanAttack || !GameManager.Instance.abilityManager.CanDash ||
    //        !GameManager.Instance.abilityManager.CanWallJump || !GameManager.Instance.abilityManager.CanIDash ||
    //        !GameManager.Instance.abilityManager.CanHover)
    //    {
    //        Logger.LogInfo("Early Abilities Given");
    //        GameManager.Instance.abilityManager.CanAttack = true;
    //        GameManager.Instance.abilityManager.CanDash = true;
    //        GameManager.Instance.abilityManager.CanWallJump = true;
    //        GameManager.Instance.abilityManager.CanIDash = true;
    //        GameManager.Instance.abilityManager.CanHover = true;
    //    }
    //}

}
