#!/usr/bin/perl
use warnings;
use strict;
sub is_same(\@\@);

my @arr1 = (1,2,3,4,5);
my @arr2 = (1,2,3,4,5);

is_same(@arr1,@arr2);
sub is_same(\@\@){
my ($ref_one, $ref_two) = @_;
return 0 unless @$ref_one == @$ref_two;
for my $i (0 .. $#$ref_one){
	return 0 unless ${$ref_one}[$i] == ${$ref_two}[$i];
}
print "Two arrays are equal\n";
return 1;
}

