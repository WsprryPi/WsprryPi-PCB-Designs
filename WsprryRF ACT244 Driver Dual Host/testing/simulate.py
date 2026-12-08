"""Read transient vectors from shared ngspice."""
import ctypes as ct

import numpy as np


class VectorInfo(ct.Structure):
    _fields_ = [
        ("name", ct.c_char_p),
        ("type", ct.c_int),
        ("flags", ct.c_short),
        ("real", ct.POINTER(ct.c_double)),
        ("complex", ct.c_void_p),
        ("length", ct.c_int),
    ]


class Spice:
    def __init__(self, library):
        self.lib = ct.CDLL(library)
        self.logs = []
        log_callback = ct.CFUNCTYPE(ct.c_int, ct.c_char_p, ct.c_int, ct.c_void_p)
        exit_callback = ct.CFUNCTYPE(ct.c_int, ct.c_int, ct.c_bool, ct.c_bool, ct.c_int, ct.c_void_p)
        # ngspice retains both callbacks for the life of the simulation.
        self.on_log = log_callback(self.log)
        self.on_exit = exit_callback(lambda *args: 0)
        self.lib.ngSpice_Init.argtypes = [ct.c_void_p] * 7
        self.lib.ngSpice_Init(self.on_log, None, self.on_exit, None, None, None, None)
        self.lib.ngSpice_Command.argtypes = [ct.c_char_p]
        self.lib.ngSpice_Circ.argtypes = [ct.POINTER(ct.c_char_p)]
        self.lib.ngGet_Vec_Info.argtypes = [ct.c_char_p]
        self.lib.ngGet_Vec_Info.restype = ct.POINTER(VectorInfo)

    def log(self, message, *_):
        self.logs.append(message.decode(errors="replace"))
        return 0

    def run(self, lines, name):
        deck = (ct.c_char_p * (len(lines) + 1))(*(line.encode() for line in lines), None)
        if self.lib.ngSpice_Circ(deck) or self.lib.ngSpice_Command(b"run"):
            raise RuntimeError(name + "\n" + "\n".join(self.logs[-20:]))
        if any("Error" in line or "aborted" in line for line in self.logs):
            raise RuntimeError(name + "\n" + "\n".join(self.logs[-20:]))

    def vec(self, name):
        info = self.lib.ngGet_Vec_Info(name.encode())
        if not info or info.contents.length < 1:
            raise RuntimeError("Missing ngspice vector " + name)
        return np.ctypeslib.as_array(info.contents.real, shape=(info.contents.length,)).copy()
