#!/usr/bin/perl

use strict;
use warnings;

# Sleep BEFORE printing anything
# This ensures the timeout occurs before any output
sleep(10);

# This should never be reached due to timeout
print "Content-Type: text/html\r\n";
print "Status: 200\r\n";
print "\r\n";
print "<html>\n";
print "<head><title>CGI Timeout Test</title></head>\n";
print "<body>\n";
print "<h1>If you see this, the timeout did NOT work!</h1>\n";
print "</body>\n";
print "</html>\n";
