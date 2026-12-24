"""Manim Community scenes, render individually: manim -ql manim_scenes.py SecantToTangent."""
from manim import *
import numpy as np

class NumberLineIntro(Scene):
    def construct(self):
        title=Text('Numbers have direction').to_edge(UP)
        axis=NumberLine(x_range=[-5,5,1],length=10,include_numbers=True)
        dot=Dot(axis.n2p(-3),color=YELLOW)
        self.play(Write(title),Create(axis),FadeIn(dot))
        self.play(dot.animate.move_to(axis.n2p(2)),run_time=3)
        self.play(Write(Text('From -3 to 2: move 5 units right',font_size=32).to_edge(DOWN)))
        self.wait(2)

class FunctionMachine(Scene):
    def construct(self):
        ax=Axes(x_range=[-3,3,1],y_range=[0,9,1],x_length=8,y_length=5).shift(DOWN*.3)
        self.add(Text('Input x, output x squared').to_edge(UP),ax)
        self.play(Create(ax.plot(lambda x:x*x,color=TEAL)))
        t=ValueTracker(-2)
        dot=always_redraw(lambda:Dot(ax.c2p(t.get_value(),t.get_value()**2),color=YELLOW))
        self.add(dot);self.play(t.animate.set_value(2),run_time=5);self.wait()

class LimitHole(Scene):
    def construct(self):
        ax=Axes(x_range=[-1,3,1],y_range=[0,8,1],x_length=8,y_length=5).shift(DOWN*.3)
        self.add(Text('A limit can exist at a hole').to_edge(UP),ax)
        f=lambda x:x*x+x+1
        self.play(Create(ax.plot(f,x_range=[-1,0.985],color=TEAL)),Create(ax.plot(f,x_range=[1.015,2.2],color=TEAL)))
        self.add(Circle(radius=.08,color=TEAL,fill_opacity=1,fill_color=BLACK).move_to(ax.c2p(1,3)))
        h=ValueTracker(.7)
        dots=always_redraw(lambda:VGroup(*[Dot(ax.c2p(1+s*h.get_value(),f(1+s*h.get_value())),color=YELLOW) for s in [-1,1]]))
        self.add(dots);self.play(h.animate.set_value(.04),run_time=4)
        self.play(Write(Text('Both sides approach 3',font_size=30).to_edge(DOWN)));self.wait()

class SecantToTangent(Scene):
    def construct(self):
        ax=Axes(x_range=[-1,3,1],y_range=[-1,7,1],x_length=8,y_length=5).shift(DOWN*.3)
        self.add(Text('Average rate becomes instantaneous rate').scale(.7).to_edge(UP),ax)
        self.play(Create(ax.plot(lambda x:x*x,x_range=[-1,2.5],color=TEAL)))
        h=ValueTracker(1.3)
        line=always_redraw(lambda:Line(ax.c2p(0,1-(2+h.get_value())),ax.c2p(2.5,1+1.5*(2+h.get_value())),color=YELLOW))
        point=always_redraw(lambda:Dot(ax.c2p(1+h.get_value(),(1+h.get_value())**2),color=YELLOW))
        self.add(line,point,Dot(ax.c2p(1,1),color=WHITE));self.play(h.animate.set_value(.001),run_time=5)
        self.play(Write(Text('Slope approaches 2',font_size=30).to_edge(DOWN)));self.wait()

class RiemannRectangles(Scene):
    def construct(self):
        ax=Axes(x_range=[0,2.5,.5],y_range=[0,5,1],x_length=8,y_length=5).shift(DOWN*.3)
        graph=ax.plot(lambda x:x*x,x_range=[0,2],color=TEAL)
        self.add(Text('From rectangles to an integral').to_edge(UP),ax,graph)
        previous=None
        for n in [2,4,8,16,32]:
            rect=ax.get_riemann_rectangles(graph,x_range=[0,2],dx=2/n,input_sample_type='right',color=[BLUE,TEAL],fill_opacity=.5,stroke_width=.5)
            caption=Text(f'{n} rectangles; right sum = {sum((2*i/n)**2*(2/n) for i in range(1,n+1)):.3f}',font_size=28).to_edge(DOWN)
            if previous:self.play(FadeOut(previous[0]),FadeOut(previous[1]),FadeIn(rect),FadeIn(caption))
            else:self.play(FadeIn(rect),Write(caption))
            previous=(rect,caption)
            self.wait(.5)
        self.play(FadeOut(previous[1]),Write(Text('Exact integral: 8/3',font_size=30).to_edge(DOWN)));self.wait()

class BetweenCurves(Scene):
    def construct(self):
        ax=Axes(x_range=[0,1.2,.2],y_range=[0,1.2,.2],x_length=7,y_length=5).shift(DOWN*.3)
        self.add(Text('Area is top minus bottom').to_edge(UP),ax)
        top=ax.plot(lambda x:x,x_range=[0,1],color=TEAL);bot=ax.plot(lambda x:x*x,x_range=[0,1],color=YELLOW)
        self.play(Create(top),Create(bot));self.play(FadeIn(ax.get_area(top,x_range=[0,1],bounded_graph=bot,color=BLUE,opacity=.45)))
        x=ValueTracker(.1);seg=always_redraw(lambda:Line(ax.c2p(x.get_value(),x.get_value()**2),ax.c2p(x.get_value(),x.get_value()),color=WHITE,stroke_width=6))
        self.add(seg);self.play(x.animate.set_value(.9),run_time=4);self.play(Write(Text('Integral of x - x² from 0 to 1 = 1/6',font_size=28).to_edge(DOWN)));self.wait()

class SeriesPartialSums(Scene):
    def construct(self):
        ax=Axes(x_range=[0,50,10],y_range=[0,5,1],x_length=9,y_length=5).shift(DOWN*.3)
        self.add(Text('Terms and partial sums are different').to_edge(UP),ax)
        sums=[0,0,0]; groups=[VGroup(),VGroup(),VGroup()];colors=[TEAL,ORANGE,PURPLE]
        for n in range(1,51):
            prev=sums.copy();sums[0]+=2**(1-n);sums[1]+=1/n;sums[2]+=1/n**2
            for j in range(3):groups[j].add(Line(ax.c2p(n-1,prev[j]),ax.c2p(n,sums[j]),color=colors[j]))
        self.add(Text('Geometric (teal) | harmonic (orange) | p=2 (purple)',font_size=25).to_edge(DOWN))
        self.play(*[Create(group) for group in groups],run_time=6);self.wait(2)
