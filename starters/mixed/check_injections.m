function check_injections()
% Compute net active power injections in the current run directory.
folder = getenv("INJECTION_RUN_DIR");
assert(~isempty(folder), "Start this example with run_paper.py.");
[~, runId] = fileparts(folder);
writelines(string(version), fullfile(folder, "version.txt"));
samples = readtable(fullfile(folder, "input.csv"));
bus_id = samples.bus_id;
injection_mw = samples.generation_mw - samples.demand_mw;
run_id = repmat(string(runId), height(samples), 1);
% Reverse row order to exercise the join by bus ID.
result = table(run_id, bus_id, injection_mw);
writetable(result(end:-1:1,:), fullfile(folder, "output.csv"));
end
