program Provercka:
	var
	i, x: integer;
begin
	readln(x);
	for i := 1 to 5 do
		if i >= x then
			writeln(i);
end.
