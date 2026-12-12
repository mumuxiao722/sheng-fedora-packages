CC      ?= cc
PKGS     = gstreamer-1.0 gstreamer-app-1.0 gstreamer-video-1.0
CFLAGS  += -O2 -Wall -Wextra $(shell pkg-config --cflags $(PKGS))
LDLIBS  += $(shell pkg-config --libs $(PKGS))

all: sheng-camera

sheng-camera: sheng-camera.c
	$(CC) $(CFLAGS) -o $@ $< $(LDLIBS)

clean:
	rm -f sheng-camera

.PHONY: all clean
