#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Apr 20 22:42:44 2026

@author: Vagrant
"""


class MazeError:
    def __init__(self, message: str) -> None:
        self.message = message
    
    def __str__(self) -> None:
        print(f'MazeError: {self.message}')