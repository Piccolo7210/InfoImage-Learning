#!/usr/bin/perl
#time.plx
use warnings;
use strict;
$| = 1; #By default the buffering is set to 0 and it doesn't buffer.
for (1...20) {
print ".";
sleep 1;
}
print "\n";
