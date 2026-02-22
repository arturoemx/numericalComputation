#! /usr/bin/env python3
#encoding: utf-8

import numpy as np
import numpy.random as rnd
from matplotlib import pyplot as plt



class sinusoidalLinComb:
    def __init__(self, params, magNoise=0):
        self.n = len(params)
        self.mag   = np.array([p[0] for p in params])
        self.omega = np.array([p[1] for p in params])
        self.phase = np.array([p[1] for p in params])
        self.magNoise = magNoise

    def eval(self, t, idx = None):
        s = np.array(t.shape, dtype=np.float64)
        if idx == None:
            idx = np.arange(self.n)
        for i in idx:
            s = s + self.mag[i] * np.cos(self.omega[i] * t + self.phase[i])
        s = s + self.magNoise * (rnd.random(t.shape)-0.5)
        return s

    def evalDeriv1(self, t, idx = None):
        s = np.array(t.shape, dtype=np.float64)
        if idx == None:
            idx = np.arange(self.n)
        for i in idx:
            s = s - self.mag[i] * self.omega[i] * np.sin(self.omega[i] * t + self.phase[i])
        s = s + self.magNoise * (rnd.random(t.shape)-0.5)
        return s

    def evalDeriv2(self, t, idx = None):
        s = np.array(t.shape, dtype=np.float64)
        if idx == None:
            idx = np.arange(self.n)
        for i in idx:
            s = s - self.mag[i] * self.omega[i] ** 2 * np.cos(self.omega[i] * t + self.phase[i])
        s = s + self.magNoise * (rnd.random(t.shape)-0.5)
        return s

    def evalInt1(self, t, idx = None):
        s = np.array(t.shape, dtype=np.float64)
        if idx == None:
            idx = np.arange(self.n)
        for i in idx:
            s = s + (self.mag[i] / self.omega[i]) * (np.sin(self.omega[i] * t + self.phase[i]) - np.sin(self.phase[i]))
        s = s + self.magNoise * (rnd.random(t.shape)-0.5)
        return s

    def evalInt2(self, t, idx = None):
        s = np.array(t.shape, dtype=np.float64)
        if idx == None:
            idx = np.arange(self.n)
        for i in idx:
            s = s + (self.mag[i] / self.omega[i]**2) * (np.cos(self.phase[i]) - np.cos(self.omega[i] * t + self.phase[i]))
        s = s + self.magNoise * (rnd.random(t.shape)-0.5)
        return s

    def evFunc(self, t, evType = None, idx = None):
    	if evType == 'justEval':
    		return self.eval(t, idx)
    	elif evType == 'evalDeriv1':
    		return self.evalDeriv1(t, idx)
    	elif evType == 'evalDeriv2':
    		return self.evalDeriv2(t, idx)
    	elif evType == 'evalInt1':
    		return self.evalInt1(t, idx)
    	elif evType == 'evalInt2':
    		return self.evalInt2(t, idx)


    def drawSignals(self, t, ax, idx = None, evType = 'justEval', sep = 3, sumFlag = True):
        color = ['b', 'r', 'm', 'k', 'g', 'c', 'y']
        nC = len(color)
        if idx == None:
            idx = np.arange(self.n)
        offset = 0
        s=[]
        
        if sumFlag == True:
        	s.append(self.evFunc(t, evType))
        	h = 0
        else:
        	s.append(self.evFunc(t, evType, [idx[0]]))
        	h = 1
        mnOld, mxOld, avOld = np.min(s[0]),np.max(s[0]),np.mean(s[0])
        mnOld, mxOld = avOld-mnOld, mxOld-avOld
        l = ax.plot(t, s[0], color[h])
        Lines=[l]
        k=1
        print("Offset[0] = 0")
        for j in range(h,len(idx)):
            i = idx[j]
            s.append(self.evFunc(t, evType, [i]))
            mn, mx, av = np.min(s[k]),np.max(s[k]),np.mean(s[k])
            mn, mx = av-mn, mx-av
            offset = offset + mxOld + mn + sep
            mxOld = mx
            print("Offset[k] = ", offset)
            l = ax.plot(t, s[k]+offset, color[(k+h)%nC])
            Lines.append(l)
            k = k + 1
        return Lines


s0 = [1.5, 3/4,   np.pi / 7]
s1 = [  5,   1,           0]
s2 = [  2,   2, 3 * np.pi/5]
s3 = [  1,   5,     np.pi/2]


signalS = sinusoidalLinComb([s0, s1, s2, s3])

t = np.linspace(0, 16*np.pi, 8*360)

figA, axA = plt.subplots()

LinesA = signalS.drawSignals(t, axA)

figAd1, axAd1 = plt.subplots()

LinesAd1 = signalS.drawSignals(t, axAd1, idx = [0,1,2,3], evType = 'evalDeriv1', sumFlag = True)

figAd2, axAd2 = plt.subplots()

LinesAd2 = signalS.drawSignals(t, axAd2, idx = [0,1,2,3], evType = 'evalDeriv2', sumFlag = True)

figAi1, axAi1 = plt.subplots()

LinesAi1 = signalS.drawSignals(t, axAi1, idx = [0,1,2,3], evType = 'evalInt1', sumFlag = True)

figAi2, axAi2 = plt.subplots()

LinesAi1 = signalS.drawSignals(t, axAi2, idx = [0,1,2,3], evType = 'evalInt2', sumFlag = True)

plt.show()
