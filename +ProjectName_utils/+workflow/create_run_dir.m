function [runDir, runId] = create_run_dir(parentDir)
%CREATE_RUN_DIR Reserve a fresh directory before writing any run output.
arguments
    parentDir (1,1) string
end

ProjectName_utils.io.ensure_dir(parentDir);
[~, token] = fileparts(tempname(parentDir));
stamp = string(datetime("now", "TimeZone", "UTC", "Format", "yyyyMMdd_HHmmss_SSS"));
runId = stamp + "Z_" + string(token);
runDir = fullfile(parentDir, runId);
[ok, message, messageId] = mkdir(runDir);
assert(ok && isempty(messageId), 'ProjectName:RunDirectoryUnavailable', ...
    'Cannot reserve a new output directory at %s. %s', runDir, message);
end
