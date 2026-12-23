%% Tests

rng(0);
min_v = 0.01;
max_p = 10;
f     = (1:0.5:40)';


% Test 1. 2 peaks
figure
true_b = 2.0; true_chi = 1.5;
y = true_b - true_chi * log10(f); % aperiodic component
y = y + 0.8 * exp(-(f - 10).^2 / (2 * 1.5^2)); % alpha-like peak
y = y + 0.4 * exp(-(f - 22).^2 / (2 * 2.0^2)); % beta-like peak
y = y + 0.02 * randn(size(f));

neurospec(f, y, max_p, min_v)


% Test 2. Single peak
figure
y = true_b - true_chi * log10(f); % aperiodic component
y = y + 0.8 * exp(-(f - 10).^2 / (2 * 1.5^2));
y = y + 0.02 * randn(size(f));

neurospec(f, y, max_p, min_v)


% Test 3. Weak peak
figure
y = true_b - true_chi * log10(f); % aperiodic component
y = y + 0.002 * exp(-(f - 10).^2 / (2 * 1.5^2));
y = y + 0.02 * randn(size(f));

neurospec(f, y, max_p, min_v)


% Test 4. Overlapping peaks
figure
y = true_b - true_chi * log10(f); % aperiodic component
y += 0.8 * exp(-(f - 10).^2 / (2 * 1.5^2));
y += 0.4 * exp(-(f - 11.5).^2 / (2 * 4^2));
y = y + 0.02 * randn(size(f));

neurospec(f, y, max_p, min_v)


% Test 5. Strong noise
figure
true_b = 2.0; true_chi = 1.5;
y = true_b - true_chi * log10(f); % aperiodic component
y = y + 0.8 * exp(-(f - 10).^2 / (2 * 1.5^2)); % alpha-like peak
y = y + 0.4 * exp(-(f - 22).^2 / (2 * 2.0^2)); % beta-like peak
y = y + 0.2 * randn(size(f));

neurospec(f, y, max_p, min_v)


