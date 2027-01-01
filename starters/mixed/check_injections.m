function check_injections()
% Compute net active power injections in the current run directory.
[~, runId] = fileparts(pwd);
writelines(string(version), "version.txt");
samples = readtable("input.csv");
bus_id = samples.bus_id;
injection_mw = samples.generation_mw - samples.demand_mw;
run_id = repmat(string(runId), height(samples), 1);
% Reverse row order to exercise the join by bus ID.
result = table(run_id, bus_id, injection_mw);
writetable(result(end:-1:1,:), "output.csv");
end
