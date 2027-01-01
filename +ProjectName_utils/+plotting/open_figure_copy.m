function fig = open_figure_copy(file, sourceFont)
%OPEN_FIGURE_COPY Open a trusted FIG and explicitly map one Chinese font.
arguments
    file (1,1) string
    sourceFont (1,1) string
end
profile = ProjectName_utils.plotting.figure_profile();
target = profile.chineseFont;
assert(strlength(strtrim(sourceFont)) > 0 && ~strcmpi(sourceFont, profile.fontCandidates(1)), ...
    "Specify the original Chinese font name.");
assert(any(strcmpi(string(listfonts()), target)), "Missing target font %s.", target);
fig = openfig(file, 'new', 'invisible');
try
    objects = findall(fig, "-property", "FontName");
    original = strings(size(objects));
    for k = 1:numel(objects)
        original(k) = string(objects(k).FontName);
    end
    changed = false;
    for k = 1:numel(objects)
        obj = objects(k);
        if strcmpi(original(k), sourceFont)
            obj.FontName = char(target);
            changed = true;
        elseif ~strcmpi(obj.FontName, original(k))
            obj.FontName = char(original(k));
        end
        if isappdata(obj, 'PaperLabelFont') && strcmpi(getappdata(obj, 'PaperLabelFont'), sourceFont)
            setappdata(obj, 'PaperLabelFont', char(target));
            changed = true;
        end
        for prop = ["String", "XTickLabel", "YTickLabel", "ZTickLabel", "TickLabels"]
            if isprop(obj, prop)
                labels = obj.(prop);
                old = "\fontname{" + sourceFont + "}";
                if any(contains(string(labels), old), "all")
                    obj.(prop) = strrep(labels, char(old), char("\fontname{" + target + "}"));
                    changed = true;
                end
            end
        end
    end
    assert(changed, "Font %s was not found in this figure.", sourceFont);
    ProjectName_utils.plotting.apply_figure_profile(fig);
    setappdata(fig, 'PaperFontMapping', struct("source", sourceFont, "target", target));
catch cause
    delete(fig);
    rethrow(cause)
end
end
