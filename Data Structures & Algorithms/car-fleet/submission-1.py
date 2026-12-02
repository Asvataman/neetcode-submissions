class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        time = []
        car_info = list(zip(position,speed))
        car_info.sort(reverse = True)
        for car_pos, car_speed in car_info:
            t = (target-car_pos)/car_speed
            time.append(t)
            if len(time) > 1 and time[-1] <= time[-2]:
                time.pop()
        return len(time)

        # fleet = [time[0]]
        # for i in range(1,len(time)):
        #     if time[i] <= time[i-1]:
        #         time[i] = time[i-1]
        #     else:
        #         fleet.append(time[i])
        # return len(fleet)
        