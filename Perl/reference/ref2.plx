#!/usr/bin/perl
use warnings;
use strict;

my @str_array = qw(Hello Hi Bye);
my $ref = [@str_array];

for(1 .. 2){
print "Random element no$_: ${$ref}[$_] from Reference\n";
print "From Str- Element no$_: $str_array[$_]\n";

}
