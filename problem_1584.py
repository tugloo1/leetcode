from typing import List
import heapq

class Node(object):
    def __init__(self, node, edge_weight):
        self.node = node
        self.edge_weight = edge_weight

    def __repr__(self):
        return f'Node: {self.node} Edge Weight: {self.edge_weight}'

    def __lt__(self, other):
        return self.edge_weight < other.edge_weight



class Solution:
    @staticmethod
    def manhatten_dist(point1: List[int], point2: List[int]):
        return abs(point1[0] - point2[0]) + abs(point1[1] - point2[1])

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        total_cost = 0
        num_of_nodes = len(points)
        nodes = {0} # Just picking the first node
        heap = []
        for i, point in enumerate(points):
            if i in nodes:
                continue
            heap_node = Node(i, self.manhatten_dist(points[0], point))
            heap.append(heap_node)
        heapq.heapify(heap)
        print(heap)
        while len(nodes) < num_of_nodes:
            frontier_node = heapq.heappop(heap)
            print('Popped ' + str(frontier_node))
            if frontier_node.node in nodes:
                print('Skipping')
                continue
            nodes.add(frontier_node.node)
            total_cost += frontier_node.edge_weight
            # Add the next frontier
            for i, point in enumerate(points):
                if i in nodes:
                    continue
                heap_node = Node(i, self.manhatten_dist(points[frontier_node.node], point))
                heapq.heappush(heap, heap_node)



        print('Total Cost ' + str(total_cost))
        return total_cost


s = Solution()
# case1 = [[0,0],[2,2],[3,10],[5,2],[7,0]]
# o1 = 20


# assert s.minCostConnectPoints(case1) == o1
case2 = [[3,12],[-2,5],[-4,1]]
o2 = 18
assert s.minCostConnectPoints(case2) == o


    24

    Avatar: The Last Airbender

    Battlestar Galactica

    Deadwood

    Death Note: Desu nôto

    Gilmore Girls

    Lost

    Malcolm in the Middle

    Naruto

    Rome

    Six Feet Under

    The Inbetweeners

    The O.C.

    The Tudors

    The Wire

Debug output

    2000

    2010

    Evaluating The Walking Dead (2010- )

    Skipping2


    Evaluating Lost (2004-2010)

    Adding3

    Evaluating The Simpsons (1989- )

    Skipping2


    Evaluating The Wire (2002-2008)

    Adding3

    Evaluating Dark (2017-2020)

    Skipping3


    Evaluating Arrested Development (2003-2019)

    Skipping3

    Evaluating Sons of Anarchy (2008-2014)

    Skipping3

    Evaluating 13 Reasons Why (2017-2020)

    Skipping3

    Evaluating Seinfeld (1989-1998)

    Skipping3

    Evaluating Grey's Anatomy (2005- )

    Skipping2

    Evaluating Avatar: The Last Airbender (2005-2008)

    Adding3

    Evaluating The Boys (2019- )

    Skipping2

    Evaluating Two and a Half Men (2003-2015)

    Skipping3

    Evaluating Death Note: Desu nôto (2006-2007)

    Adding3

    Evaluating Lucifer (2016- )

    Skipping2

    Evaluating Heroes (II) (2006-2010)

    Skipping1

    Evaluating True Blood (2008-2014)

    Skipping3

    Evaluating Hannibal (2013-2015)

    Skipping3

    Evaluating Brooklyn Nine-Nine (2013-2022)

    Skipping3

    Evaluating Spartacus: Blood and Sand (2010-2013)

    Skipping3

    Evaluating Fringe (2008-2013)

    Skipping3

    Evaluating Community (2009-2015)

    Skipping3

    Evaluating Mindhunter (2017-2019)

    Skipping3

    Evaluating The 100 (2014-2020)

    Skipping3

    Evaluating Parks and Recreation (2009-2020)

    Skipping3

    Evaluating Futurama (1999-2013)

    Skipping3

    Evaluating Gotham (2014-2019)

    Skipping3

    Evaluating Once Upon a Time (2011-2018)

    Skipping3

    Evaluating Mad Men (2007-2015)

    Skipping3

    Evaluating Shameless (2011-2021)

    Skipping3

    Evaluating Shingeki no kyojin (2013- )

    Skipping2

    Evaluating Doctor Who (2005- )

    Skipping2

    Evaluating Agents of S.H.I.E.L.D. (2013-2020)

    Skipping3

    Evaluating The Blacklist (2013- )

    Skipping2

    Evaluating Jessica Jones (2015-2019)

    Skipping3

    Evaluating New Girl (2011-2018)

    Skipping3

    Evaluating It's Always Sunny in Philadelphia (2005- )

    Skipping2

    Evaluating Ozark (2017- )

    Skipping2

    Evaluating The Punisher (2017-2019)

    Skipping3

    Evaluating Twin Peaks (1990-1991)

    Skipping3

    Evaluating The Handmaid's Tale (2017- )

    Skipping2

    Evaluating 24 (2001-2010)

    Adding3

    Evaluating Californication (2007-2014)

    Skipping3

    Evaluating The Mentalist (2008- )

    Skipping2

    Evaluating Downton Abbey (2010-2015)

    Skipping3

    Evaluating Person of Interest (2011-2016)

    Skipping3

    Evaluating The Umbrella Academy (2019- )

    Skipping2

    Evaluating Sex Education (2019- )

    Skipping2

    Evaluating Entourage (2004-2011)

    Skipping3

    Evaluating Big Little Lies (2017-2019)

    Skipping3

    Evaluating Rome (2005-2007)

    Adding3

    Evaluating Gossip Girl (2007-2012)

    Skipping3

    Evaluating That '70s Show (1998-2006)

    Skipping3

    Evaluating Battlestar Galactica (2004-2009)

    Adding3

    Evaluating Pretty Little Liars (2010-2017)

    Skipping3

    Evaluating The Crown (2016- )

    Skipping2

    Evaluating The End of the F***ing World (2017-2019)

    Skipping3

    Evaluating You (2018- )

    Skipping2

    Evaluating Altered Carbon (2018-2020)

    Skipping3

    Evaluating Castle (2009-2016)

    Skipping3

    Evaluating Bones (2005-2017)

    Skipping3

    Evaluating Sense8 (2015-2018)

    Skipping3

    Evaluating Archer (2009- )

    Skipping2

    Evaluating Glee (2009-2015)

    Skipping3

    Evaluating The IT Crowd (2006-2013)

    Skipping3

    Evaluating Buffy the Vampire Slayer (1997-2003)

    Skipping3

    Evaluating How to Get Away with Murder (2014-2020)

    Skipping3

    Evaluating Chuck (2007-2012)

    Skipping3

    Evaluating Teen Wolf (2011-2017)

    Skipping3

    Evaluating Silicon Valley (2014-2019)

    Skipping3

    Evaluating Outlander (2014- )

    Skipping2

    Evaluating Hagane no renkinjutsushi (2009-2012)

    Skipping3

    Evaluating The Fresh Prince of Bel-Air (1990-1996)

    Skipping3

    Evaluating Luther (2010-2019)

    Skipping3

    Evaluating Six Feet Under (2001-2005)

    Adding3

    Evaluating NCIS: Naval Criminal Investigative Service (2003- )

    Skipping2

    Evaluating Riverdale (2017- )

    Skipping2

    Evaluating White Collar (2009-2014)

    Skipping3

    Evaluating The Originals (2013-2018)

    Skipping3

    Evaluating Malcolm in the Middle (2000-2006)

    Adding3

    Evaluating Luke Cage (2016-2018)

    Skipping3

    Evaluating American Dad! (2005- )

    Skipping2

    Evaluating One Punch Man: Wanpanman (2015- )

    Skipping2

    Evaluating The Good Place (2016-2020)

    Skipping3

    Evaluating Iron Fist (2017-2018)

    Skipping3

    Evaluating BoJack Horseman (2014-2020)

    Skipping3

    Evaluating Fear the Walking Dead (2015- )

    Skipping2

    Evaluating Penny Dreadful (2014-2016)

    Skipping3

    Evaluating Supergirl (2015-2021)

    Skipping3

    Evaluating The Expanse (2015- )

    Skipping2

    Evaluating Cobra Kai (2018- )

    Skipping2

    Evaluating Grimm (2011-2017)

    Skipping3

    Evaluating Top Gear (2002- )

    Skipping2

    Evaluating This Is Us (2016- )

    Skipping2

    Evaluating Sex and the City (1998-2004)

    Skipping3

    Evaluating The Newsroom (2012-2014)

    Skipping3

    Evaluating Curb Your Enthusiasm (2000- )

    Skipping2

    Evaluating Weeds (2005-2012)

    Skipping3

    Evaluating Star Trek: The Next Generation (1987-1994)

    Skipping3

    Evaluating Fleabag (2016-2019)

    Skipping3

    Evaluating Orphan Black (2013-2017)

    Skipping3

    Evaluating Gilmore Girls (2000-2007)

    Adding3

    Evaluating Elementary (2012-2019)

    Skipping3

    Evaluating Bates Motel (2013-2017)

    Skipping3

    Evaluating Love, Death & Robots (2019- )

    Skipping2

    Evaluating Star Trek: Discovery (2017- )

    Skipping2

    Evaluating Deadwood (2004-2006)

    Adding3

    Evaluating Bodyguard (2018)

    Evaluating Broadchurch (2013-2017)

    Skipping3

    Evaluating Misfits (2009-2013)

    Skipping3

    Evaluating Black Sails (2014-2017)

    Skipping3

    Evaluating Legends of Tomorrow (2016- )

    Skipping2

    Evaluating The OA (2016-2019)

    Skipping3

    Evaluating 2 Broke Girls (2011-2017)

    Skipping3

    Evaluating Jack Ryan (2018- )

    Skipping2

    Evaluating The Sinner (2017- )

    Skipping2

    Evaluating The Man in the High Castle (2015-2019)

    Skipping3

    Evaluating Banshee (2013-2016)

    Skipping3

    Evaluating Making a Murderer (2015-2018)

    Skipping3

    Evaluating Scam 1992: The Harshad Mehta Story (2020)

    Evaluating Killing Eve (2018- )

    Skipping2

    Evaluating The Last Kingdom (2015- )

    Skipping2

    Evaluating Psych (2006-2014)

    Skipping3

    Evaluating After Life (2019- )

    Skipping2

    Evaluating The Americans (2013-2018)

    Skipping3

    Evaluating Naruto: Shippûden (2007-2017)

    Skipping3

    Evaluating The Fall (I) (2013-2016)

    Skipping1

    Evaluating Stargate SG-1 (1997-2007)

    Skipping3



    Evaluating Terra Nova (2011)

    Evaluating CSI: Crime Scene Investigation (2000-2015)

    Skipping3

