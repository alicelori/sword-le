#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright (c) CS GROUP 2026
#
# This file is part of the sword-le project:
#  https://github.com/csgroup-oss/sword-le
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
#
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Package sword-le."""

from importlib.metadata import PackageNotFoundError, version
import logging

try:
    __version__ = version("sword-le")
except PackageNotFoundError:
    __version__ = "unknown"


logging.basicConfig(
    level=logging.INFO,
    format=(
        "[%(asctime)s][%(levelname)s][%(filename)s:%(funcName)s] %(message)s"
    ),
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)