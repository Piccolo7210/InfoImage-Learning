#!/usr/bin/perl
use warnings;
use strict;

print "Give a number to get the sum of 1 ..n. You n is: \n"; 
my $n = <STDIN>;
my $total = total(1 .. $n);
print "The total is: $total\n";
sub total{
	my $total = 0;
	$total += $_ for @_;
	# $total; keeping this at the end of the sub routine is called returning statement
	return $total;
}
