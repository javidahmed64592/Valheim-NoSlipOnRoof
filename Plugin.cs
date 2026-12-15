using BepInEx;

using HarmonyLib;

using Jotunn.Utils;

using NoSlipOnRoof.Core;

namespace NoSlipOnRoof;

[BepInPlugin(PluginGUID, PluginName, PluginVersion)]
[BepInDependency(Jotunn.Main.ModGuid)]
[NetworkCompatibility(CompatibilityLevel.NotEnforced, VersionStrictness.None)]
public class NoSlipOnRoofPlugin : BaseUnityPlugin
{
    public const string PluginGUID = "javidahmed64592.nosliponroof";
    public const string PluginName = "No Slip On Roof";
    public const string PluginVersion = "1.1.1";

    private Harmony _harmony;

    private void Awake()
    {
        _harmony = new Harmony(PluginGUID);
        _ = SafePatcher.PatchAll(_harmony, Config, Logger);

        ConfigReload.Watch(this, Logger);
    }

    private void OnDestroy()
    {
        ConfigReload.Stop();
        _harmony?.UnpatchSelf();
    }
}
