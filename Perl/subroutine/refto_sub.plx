#!/usr/bin/perl
use warnings;
use strict;

sub hello();

my $sub_ref = \&hello;
&$sub_ref;
sub hello(){
print "Hello Hi bye\n";
}
