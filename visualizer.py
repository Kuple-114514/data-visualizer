#!/usr/bin/env python3
"""数据可视化工具"""

import matplotlib.pyplot as plt
import pandas as pd

def plot_line(data, labels, title="折线图"):
    """绘制折线图"""
    plt.figure(figsize=(10, 6))
    for i, d in enumerate(data):
        plt.plot(d, label=labels[i] if i < len(labels) else f"Series {i+1}")
    plt.title(title)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_bar(data, labels, title="柱状图"):
    """绘制柱状图"""
    plt.figure(figsize=(10, 6))
    plt.bar(range(len(data)), data, label=labels[0] if labels else "数据")
    plt.title(title)
    plt.xlabel("类别")
    plt.ylabel("值")
    plt.legend()
    plt.show()

def plot_pie(data, labels, title="饼图"):
    """绘制饼图"""
    plt.figure(figsize=(10, 6))
    plt.pie(data, labels=labels, autopct='%1.1f%%')
    plt.title(title)
    plt.show()

if __name__ == "__main__":
    # 示例数据
    print("数据可视化工具")
    print("1. 折线图 2. 柱状图 3. 饼图")
    choice = input("选择图表类型: ")
    
    if choice == "1":
        plot_line([[1,2,3,4,5], [2,4,6,8,10]], ["A", "B"], "示例折线图")
    elif choice == "2":
        plot_bar([10, 20, 15, 25, 30], ["A", "B", "C", "D", "E"], "示例柱状图")
    elif choice == "3":
        plot_pie([30, 20, 50], ["A", "B", "C"], "示例饼图")
