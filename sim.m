clf;
rng(0);

%% Generating PSD

f = (1:0.5:40)'; % 1-40 Hz

min_v = 0.01;
max_p = 10;

true_b = 2.0; true_chi = 1.5;
y = true_b - true_chi * log10(f); % aperiodic component
y = y + 0.8 * exp(-(f - 10).^2 / (2 * 1.5^2)); % alpha-like peak
y = y + 0.4 * exp(-(f - 22).^2 / (2 * 2.0^2)); % beta-like peak
y = y + 0.02 * randn(size(f));

plot(f, y);

%% Estimating aperiodic fit

% In the log plane, it becomes linear and linear regression can be applied
% to estimate the offset and the slope.
params = polyfit(log10(f), y, 1);
apc    = params(2) + (params(1)*log10(f));

%% Remove aperiodic fit
y = y - apc;

hold on;
plot(f, y); plot(f, apc);

%% Extracting peaks
peaks = zeros(0, 5);

% Identify peaks
for i = 1:max_p

  % Identify peak parameters
  [g_param, con] = gaussian_peaks_identifier(y, min_v, f);

  if (!con)
    break
  endif

  % Store peaks
  peaks(i,:) = g_param;

  % Fit the peak
  g_dist = generate_periodic(g_param(1), g_param(2), g_param(3), f);

  % remove peak
  y = y - g_dist;

endfor

%% Add the estimated aperiodic back
y = y + apc;
plot(f, y);
