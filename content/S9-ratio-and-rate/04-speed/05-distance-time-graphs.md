---
title: Distance-time graphs
---

Leo rides his bike to a friend's house. He rides 6 km in 30 minutes, stops for 15 minutes at a shop, and rides the last 4 km in 20 minutes. A list of numbers does not show the trip at a glance. A graph does: you can see at once when Leo rode and when he stopped.

## A graph of a trip

::: definition def:spd-distance-time-graph (Distance-time graph) {lean="none: school language for the graph of a position as a function of time; the hidden layer states the facts about the numbers"}
A **distance-time graph** shows a trip on two axes. The time goes along the horizontal axis and the distance from a fixed place goes up the vertical axis. A point $(t, d)$ on the graph says that at the time $t$ the traveller is at the distance $d$ from the place.
:::

The fixed place is often the start of the trip, and the time starts at 0 when the trip starts. @fig:spd-graph-steady shows three trips at steady speeds over 2 hours: a walk at 4 km/h, a bike ride at 12 km/h and a scooter at 20 km/h.

::: figure fig:spd-graph-steady {fig=s9-spd-graph-steady width=1}
Distance-time graphs of three steady speeds. Each one is a straight line through 0, and the faster the speed, the steeper the line. On the bike line, a step of 1 hour across goes 12 km up.
:::

Read the bike line. After 1 hour the bike is 12 km from the start, so the point $(1, 12)$ is on the line. After 1.5 hours it is $12 \times 1.5 = 18$ km from the start, so $(1.5, 18)$ is on the line. Each point is a pair of a time and a distance, as on the double number line of @fig:spd-steady.

::: proposition prop:spd-straight-line (A steady speed is a straight line)
At a steady speed, the distance-time graph is a straight line through the point $(0, 0)$. For each unit of time to the right, the line goes up by the speed. So a faster speed gives a steeper line.
:::

::: proof
At the time 0 the traveller is at the start, so $(0, 0)$ is on the graph. Take a step of one unit of time to the right. In each unit of time the traveller goes the same distance, the speed. So each step of one unit across goes up by the speed, wherever on the graph the step starts. In the same way, a step of half a unit goes up by half the speed. Every step of the same size across goes the same amount up, so the graph never bends: it is a straight line. A faster traveller goes up more for each unit across, so the line is steeper.
:::

A straight line through 0 is the graph of a proportional relationship, and Chapter 9 is about all such lines.

To read a speed from a straight line through 0, choose a point on the line where you can read both numbers well, and divide the distance by the time. On the scooter line in @fig:spd-graph-steady, the point $(2, 40)$ gives $40 \div 2 = 20$ km/h. You can also use any step along the line: on the bike line, the step from $(1, 12)$ to $(2, 24)$ is 1 hour across and 12 km up, so the speed is 12 km/h.

::: example ex:spd-not-a-graph (A line that cannot be a trip)
A vertical line cannot be part of a distance-time graph. A vertical line from $(1, 5)$ to $(1, 8)$ would say that at the time 1 hour the traveller is 5 km from home and also 8 km from home. Nobody is in two places at one time. And a line that goes to the left would go back in time. A distance-time graph can go up, go down, or stay flat, but never straight up and never to the left.
:::

## Stops and changes of speed

A trip with changes of speed is a graph of straight pieces, one for each part at a steady speed. @fig:spd-graph-stop shows Leo's ride.

::: figure fig:spd-graph-stop {fig=s9-spd-graph-stop width=1}
Leo's ride as a distance-time graph: 6 km in 30 minutes, a stop of 15 minutes, and 4 km in 20 minutes. The flat piece is the stop. Both moving pieces are at 12 km/h.
:::

The flat piece from 30 to 45 minutes is the stop. While Leo stops, the time goes on but the distance from home does not change. So the line goes across but not up, and the speed is 0.

::: example ex:spd-read-graph (Reading Leo's ride)
Find Leo's speed on each piece of @fig:spd-graph-stop, and his average speed for the whole ride.

Step 1. Find the corners of the graph. They are $(0, 0)$, $(30, 6)$, $(45, 6)$ and $(65, 10)$, with the time in minutes and the distance in km.

Step 2. For each piece, divide how far up it goes by how far across it goes, in hours. The first piece goes 6 km in 30 minutes, which is 0.5 h, and $6 \div 0.5 = 12$ km/h. The second piece is flat: 0 km/h, a stop. The third piece goes 4 km in 20 minutes, which is $\tfrac{1}{3}$ h, and $4 \div \tfrac{1}{3} = 12$ km/h.

Step 3. For the average speed, use the whole ride. Leo goes 10 km in 65 minutes, which is $\tfrac{65}{60} = \tfrac{13}{12}$ h. His average speed is $10 \div \tfrac{13}{12} = \tfrac{120}{13} \approx 9.2$ km/h. It is less than 12 km/h because the stop adds time and no distance.
:::

## Where two travellers meet

A graph can show two travellers at once. Mai walks from her home at 5 km/h on a road to a village 12 km away. At the same time Leo cycles from the village toward Mai's home at 15 km/h, on the same road. Where do they meet? In @fig:spd-meet the distance is measured from Mai's home. Mai's line starts at 0 and goes up. Leo comes nearer to Mai's home, so his line starts at 12 km and goes down.

::: figure fig:spd-meet {fig=s9-spd-meet width=1}
Mai walks from home at 5 km/h. At the same time Leo cycles toward her from 12 km away at 15 km/h. The distance is measured from Mai's home. The lines cross at 36 minutes and 3 km: there they meet.
:::

They meet when they are at the same place at the same time: at a point on both lines, where the lines cross. In @fig:spd-meet that is after 36 minutes, 3 km from Mai's home.

You can check this with the three facts. In 36 minutes, which is 0.6 h, Mai walks $5 \times 0.6 = 3$ km. Leo cycles $15 \times 0.6 = 9$ km, so he is $12 - 9 = 3$ km from Mai's home. There is also a way without the graph. Each hour, the gap between them shrinks by $5 + 15 = 20$ km. The gap is 12 km, so it closes after $12 \div 20 = 0.6$ h, which is 36 minutes.

::: pitfall pit:spd-not-a-map (The graph is not a picture of the road)
Leo looks at the line of @fig:spd-graph-stop and says: "I rode up a hill, then on flat ground, then up another hill." But the graph does not show hills. A line that goes up means that the distance from home grows. A flat piece means a stop, not flat ground. A line that goes down, as Leo's line in @fig:spd-meet, means coming nearer to the fixed place, not going downhill. Before you read a graph, read the names of its axes.
:::

::: check chk:spd-graphs
1. A distance-time graph of a steady trip goes through $(0, 0)$ and $(3, 45)$, with the time in hours and the distance in km. Find the speed.
2. Two straight lines through 0 show two cyclists. One line is steeper. Which cyclist is faster?
3. A graph has a flat piece from 10 to 25 minutes. What does the traveller do then?
4. Two friends live 10 km apart and walk toward each other at 4 km/h and 6 km/h. After how long do they meet?
:::
