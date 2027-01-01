#!/usr/bin/perl
use warnings;
use strict;
sub get_array();

my ($ref1,$ref2) = get_array();
print "First Referrenced Array values: \n";
for my $i (0.. $#$ref1){
print "${$ref1}[$i]\n";
}
print "Second Referrenced Array values: \n";
for my $i (0.. $#$ref2){
print "${$ref2}[$i]\n";
}

sub get_array(){
	my @refrs = ([1,2,3,4], [5,6,7,8]);
	return @refrs;
}
