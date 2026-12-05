rng(0);

%% Generating PSD

f = (1:0.5:40)'; % 1-40 Hz

true_b = 2.0; true_chi = 1.5;
y = true_b - true_chi * log10(f); % aperiodic component
y = y + 0.8 * exp(-(f - 10).^2 / (2 * 1.5^2)); % alpha-like peak
y = y + 0.4 * exp(-(f - 22).^2 / (2 * 2.0^2)); % beta-like peak
y = y + 0.02 * randn(size(f));

plot(f, y);

% Estimating aperiodic fit

