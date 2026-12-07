using Godot;

namespace Elit3D.Brand;

/// <summary>
/// Elit3D brand colours: the green and neutral ramps, the semantic colours and the role colours of the dark and light themes.
/// </summary>
public static class BrandColors
{
    public static readonly Color Green50 = new(0xEAFBE9FF);
    public static readonly Color Green100 = new(0xD4F6D2FF);
    public static readonly Color Green200 = new(0xAEEEACFF);
    public static readonly Color Green300 = new(0x86E386FF);
    public static readonly Color Green400 = new(0x5FD45FFF);
    public static readonly Color Green500 = new(0x42B347FF);
    public static readonly Color Green600 = new(0x338D37FF);
    public static readonly Color Green700 = new(0x286B2AFF);
    public static readonly Color Green800 = new(0x1C4B1EFF);
    public static readonly Color Green900 = new(0x143015FF);
    public static readonly Color Green950 = new(0x0C1D0CFF);

    public static readonly Color Neutral0 = new(0xF8FBF8FF);
    public static readonly Color Neutral50 = new(0xEEF1EEFF);
    public static readonly Color Neutral100 = new(0xE0E4E0FF);
    public static readonly Color Neutral200 = new(0xC7CCC6FF);
    public static readonly Color Neutral300 = new(0xA6ADA6FF);
    public static readonly Color Neutral400 = new(0x828882FF);
    public static readonly Color Neutral500 = new(0x656B65FF);
    public static readonly Color Neutral600 = new(0x4C524CFF);
    public static readonly Color Neutral700 = new(0x373C37FF);
    public static readonly Color Neutral800 = new(0x282D28FF);
    public static readonly Color Neutral850 = new(0x202420FF);
    public static readonly Color Neutral900 = new(0x181C18FF);
    public static readonly Color Neutral950 = new(0x10130FFF);

    public static readonly Color Danger = new(0xF75D59FF);
    public static readonly Color Warning = new(0xFAB72AFF);
    public static readonly Color Info = new(0x56ACF0FF);
    public static readonly Color DangerOnLight = new(0xBE222AFF);
    public static readonly Color WarningOnLight = new(0x896100FF);
    public static readonly Color InfoOnLight = new(0x036EAEFF);

    public static readonly Color DarkBackground = Neutral900;
    public static readonly Color DarkSurface = Neutral850;
    public static readonly Color DarkSurfaceRaised = Neutral800;
    public static readonly Color DarkBorder = Neutral700;
    public static readonly Color DarkText = Neutral50;
    public static readonly Color DarkTextMuted = Neutral300;
    public static readonly Color DarkAccent = Green400;
    public static readonly Color DarkAccentHover = Green300;
    public static readonly Color DarkAccentText = Green950;
    public static readonly Color DarkLink = Green300;
    public static readonly Color DarkFocus = Green400;
    public static readonly Color DarkSelection = Green800;
    public static readonly Color DarkDanger = Danger;
    public static readonly Color DarkWarning = Warning;
    public static readonly Color DarkInfo = Info;
    public static readonly Color DarkSuccess = Green400;

    public static readonly Color LightBackground = Neutral0;
    public static readonly Color LightSurface = Neutral50;
    public static readonly Color LightSurfaceRaised = Neutral100;
    public static readonly Color LightBorder = Neutral200;
    public static readonly Color LightText = Neutral900;
    public static readonly Color LightTextMuted = Neutral600;
    public static readonly Color LightAccent = Green700;
    public static readonly Color LightAccentHover = Green800;
    public static readonly Color LightAccentText = Neutral0;
    public static readonly Color LightLink = Green700;
    public static readonly Color LightFocus = Green600;
    public static readonly Color LightSelection = Green100;
    public static readonly Color LightDanger = DangerOnLight;
    public static readonly Color LightWarning = WarningOnLight;
    public static readonly Color LightInfo = InfoOnLight;
    public static readonly Color LightSuccess = Green700;
}
