#!/usr/bin/perl
use warnings;
use strict;

$_="Hello hi bye";
die "Match not found" if $_ !~ /cat/;
print "Match found"
