function profile = figure_profile(name)
%FIGURE_PROFILE Return journal figure defaults used by the template.
%
% The default profile follows IEEE graphics guidance for journals and
% conferences. Use it as a starting point, then override project- or
% venue-specific details when a target journal gives stricter instructions.

arguments
    name (1,1) string = "ieee"
end

key = lower(strrep(name, "_", "-"));
switch key
    case {"ieee", "ieee-journal", "ieee-transactions", "ieee-conference"}
        profile = ieee_profile();
    otherwise
        error("ProjectName_utils:plotting:UnknownFigureProfile", ...
            "Unknown figure profile: %s.", name);
end
end

function profile = ieee_profile()
profile = struct();
profile.name = "IEEE";
profile.source = "IEEE-oriented project default for two-column manuscripts, updated 2026-10-30";
profile.fontCandidates = "Times New Roman";
yahei = ["Microsoft YaHei", "微软雅黑"];
pingfang = ["PingFang SC", "苹方-简", "苹方 简"];
profile.chineseFont = string(getenv("PAPER_CHINESE_FONT"));
profile.chineseFamilies = {yahei, pingfang};
if strlength(profile.chineseFont) == 0
    profile.chineseFont = yahei(1);
    if ismac
        profile.chineseFont = pingfang(1);
    end
end
% MATLAB may list a localized name even for an explicitly selected family.
if ~any(strcmpi(profile.chineseFont, [yahei, pingfang]))
    profile.chineseFamilies{end+1} = profile.chineseFont;
else
    available = string(listfonts());
    for family = profile.chineseFamilies
        names = family{1};
        if any(strcmpi(profile.chineseFont, names))
            match = find(ismember(lower(names), lower(available)), 1);
            if ~isempty(match)
                profile.chineseFont = names(match);
            end
            break
        end
    end
end
profile.recommendedFonts = [profile.fontCandidates, profile.chineseFamilies{:}];
profile.lineGrid = "off";
profile.fontSizePt = 10;
profile.defaultFontSizePt = 10;
profile.minFontSizePt = 8;
profile.axisLineWidthPt = 0.75;
profile.lineWidthPt = 1.2;
profile.markerSizePt = 5;
profile.tickDir = "preserve";
profile.defaultLayout = "single-column";
profile.singleColumnWidthCm = 8.89;
profile.halfColumnWidthCm = profile.singleColumnWidthCm / 2;
profile.doubleColumnWidthCm = 18.2;
profile.maxWidthCm = profile.doubleColumnWidthCm;
profile.maxHeightCm = 22.0;
profile.previewDpi = 300;
profile.diagnosticDpi = 200;
profile.rasterColorGrayDpi = 300;
profile.rasterLineArtDpi = 600;
profile.defaultExtraFormats = "pdf";
profile.acceptedSubmissionFormats = ["ps", "eps", "pdf", "png", "tiff"];
profile.vectorSubmissionFormats = ["ps", "eps", "pdf"];
profile.accessibilityRule = "Do not rely on color alone; combine color with line style, marker, brightness, or fill pattern.";
profile.axisLabelRule = "Use quantity names with units in parentheses, not units alone.";
profile.widthRule = "Figures start at one-column width by default; authors may select half-, single-, or double-column layout and then adjust the figure manually.";
profile.fontSizeRule = "In two-column manuscripts, all figure text, including legends, normally uses 10 pt for both single- and double-column figures. All text must remain at least 8 pt at the final publication size; explicitly record any reduced font size.";
profile.legendRule = "Prefer in-axes legends with transparent backgrounds and no borders; choose position, columns, and orientation to avoid covering result curves, bars, peaks, or uncertainty bands. Place the legend above or below the axes when an in-axes layout is unsuitable.";
profile.narrativeRule = "Case-study figures should make the engineering problem, proposed-method action, matched comparison, and concrete engineering effect visible; audit metadata must not become the plotted content.";
end
