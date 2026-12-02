def read_courses(filename):
    fileReader = open( "%s"%(filename))

    fileContint = fileReader.read().split("\n")

    fileContint = fileContint[1:] ## to get rid of the indexing line 

    courses = dict()
    
    for i in fileContint:
        singleRecord = i.split(",")

        singleCourse = dict()

        singleCourse["Course Name"]=str(singleRecord[1])

        if (str(singleRecord[-1])=="" or str(singleRecord[-1])==" "):
            singleRecord = singleRecord[0:-1]
            singleCourse[str("Dependencies")]=list()

        else:
            singleCourse[str("Dependencies")]= list(singleRecord[2:])

        courses[str(singleRecord[0])] = singleCourse

    
    return courses

def build_graph(courses):
    
    graph = dict()
    indegree = dict()

    for i in courses.keys(): ## inchlaization
        graph[i]=list()
        indegree[i]=0

    for i in courses.keys():
        for j in courses[i]["Dependencies"]:
            graph[j].append(i)
            indegree[i] += 1

    return graph, indegree

def find_zero_indegree(indegree):
    queue = list()
    
    for i in indegree.keys():
        if indegree[i] == 0 :
            queue.append(i)

    return queue

def kahns_algorithm(graph, indegree, queue):

    if len(queue)==0:
        return None

    order = list()

    while(len(queue)!=0):
        VertexID  = queue[0]
        queue = queue[1:]
        order.append(VertexID)
        
        for i in graph[VertexID]:
            indegree[i] -=1
            if(indegree[i]==0):
                queue.insert(0,i)

    if len(order) != len(graph.keys()):
        return None
    
    return order

def print_order(order, courses):
    if order == None:
        print("that graph has a cycle.")
        return

    for i in order:
        print(" --> %s " %(courses[i]["Course Name"]),end="")

def order_courses():

    courses = read_courses("courses.txt")

    graphAndIndegree = build_graph(courses)
    graph = graphAndIndegree[0]
    indegree = graphAndIndegree[1]
    
    queue = find_zero_indegree(indegree)

    if queue == None:
        print_order(None)
        return

    order = kahns_algorithm(graph,indegree,queue)

    print_order(order,courses)
    

order_courses()


