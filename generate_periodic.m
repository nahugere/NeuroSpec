function opc = generate_periodic(a, c, w, f)

  opc = a * exp( -(f - c).^2/(2 * w).^2);

endfunction
