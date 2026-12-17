---
title: Đồ thị hai phía và chu trình lẻ
source: content/D1-discrete-mathematics/10-connectivity/07-odd-cycles.md
source_hash: "e1170422"
translator: agent
reviewed_by: ""
---

Chương 9 gọi một đồ thị là hai phía khi các đỉnh của nó chia thành hai phía sao cho mọi cạnh đều nối hai phía với nhau. Để chứng tỏ một đồ thị là hai phía, hãy đưa ra hai phía đó. Để chứng tỏ nó không phải, bạn cần một vật cản, và mục này chỉ ra rằng luôn có một vật cản ngắn gọn để đưa ra: một chu trình có độ dài lẻ.

## Định lý

Tô hai phía của một đồ thị hai phía bằng màu trắng và màu đen. Một hành trình đổi màu ở mỗi bước, nên một hành trình khép kín có số bước chẵn. Đặc biệt, một đồ thị hai phía không có chu trình lẻ. Chiều ngược lại là định lý của mục này.

::: theorem thm:bipartite-odd-cycle (Đồ thị hai phía và chu trình lẻ)
Một đồ thị là hai phía khi và chỉ khi nó không có chu trình nào có độ dài lẻ.
:::

::: proof
Ta đã chứng minh chiều “chỉ khi” ở trên. Với chiều “khi”, giả sử $G$ không có chu trình lẻ. Chỉ cần chia từng thành phần, vì các phía của các thành phần gộp lại cho các phía của $G$. Vì vậy cho $G$ liên thông, và cố định một đỉnh $s$. Đặt các đỉnh $v$ có $d(s, v)$ chẵn vào một phía và các đỉnh có $d(s, v)$ lẻ vào phía kia.

Giả sử một cạnh $uv$ có cả hai đầu mút ở cùng một phía, tức là $d(s, u)$ và $d(s, v)$ cùng tính chẵn lẻ. Lấy một đường đi ngắn nhất từ $s$ tới $u$, cạnh $uv$, và một đường đi ngắn nhất từ $v$ quay về $s$. Đây là một hành trình khép kín có độ dài $d(s, u) + 1 + d(s, v)$, là một số lẻ. Theo @prop:conn-odd-closed-walk, nó chứa một chu trình lẻ, mâu thuẫn. Vì vậy mỗi cạnh nối hai phía với nhau, và $G$ là hai phía.
:::

::: lean thm:bipartite-odd-cycle
:::

Chứng minh chính là một thuật toán. Chạy tìm kiếm theo chiều rộng từ một đỉnh của mỗi thành phần, và gán cho mỗi đỉnh màu là tính chẵn lẻ của khoảng cách của nó. Sau đó kiểm tra từng cạnh. Nếu không có cạnh nào nối hai đỉnh cùng màu, cách tô màu cho thấy $G$ là hai phía. Nếu có một cạnh $uv$ như vậy, thì $d(s, u) = d(s, v)$, vì khoảng cách của hai đầu mút của một cạnh chênh nhau nhiều nhất 1. Đi ngược lên cây tìm kiếm từ $u$ và từ $v$ cho tới khi hai lối đi gặp nhau tại một đỉnh $w$. Hai đường đi trên cây và cạnh $uv$ tạo thành một chu trình có độ dài $2(d(s, u) - d(s, w)) + 1$, là một số lẻ. @fig:odd-cycle-bipartite cho thấy cả hai trường hợp.

::: figure fig:odd-cycle-bipartite {fig=d1-odd-cycle-bipartite width=0.75}
Hai màu theo tính chẵn lẻ của khoảng cách tới đỉnh trên cùng 0, ghi cạnh mỗi đỉnh; các đỉnh có khoảng cách lẻ để rỗng. Bên trái: mọi cạnh đều nối một đỉnh rỗng với một đỉnh tô đặc, nên đồ thị là hai phía. Bên phải: dây cung nối hai đỉnh ở khoảng cách 1, và cùng với các đường đi trên cây tới 0, nó khép kín chu trình lẻ được tô màu.
:::

Hàm `TwoColour` của `examples/D1/bfs` làm việc này. Nó trả về hoặc một cách tô hai màu, hoặc một chu trình lẻ, trong thời gian tỉ lệ với $n + m$. Câu trả lời nào cũng có thể kiểm tra bằng tay, và đó là một tính chất tốt của một thuật toán: câu trả lời mang theo chứng minh của chính nó.

::: example ex:conn-bipartite-tests (Ba đồ thị)
Siêu lập phương $Q_d$ là hai phía: các từ có số chữ số 1 chẵn tạo thành một phía. Đồ thị Petersen thì không: năm đỉnh ngoài của nó tạo thành một chu trình độ dài 5. Chu trình $C_n$ là hai phía khi và chỉ khi $n$ chẵn. Tổng quát hơn, một đồ thị chứa một chu trình lẻ thì không phải là hai phía, dù nó có gì khác đi nữa, vì một đồ thị con của một đồ thị hai phía cũng là hai phía.
:::

::: pitfall pit:conn-odd-closed-walk (Một hành trình khép kín lẻ là đủ)
Để chứng tỏ một đồ thị không phải là hai phía, bạn có thể đưa ra bất kỳ hành trình khép kín nào có độ dài lẻ, theo @prop:conn-odd-closed-walk. Nhưng bạn không thể đưa ra một hành trình khép kín có độ dài chẵn làm chứng minh rằng một đồ thị là hai phía: $K_3$ có hành trình khép kín $(1, 2, 1)$ độ dài 2 nhưng không phải là hai phía.
:::

::: check chk:conn-bipartite
1. Đồ thị của @fig:walk-trail-path có phải là hai phía không? Hãy đưa ra hai phía hoặc một chu trình lẻ.
2. $K_4$ bỏ đi một cạnh có phải là hai phía không?
3. Một đồ thị liên thông là hai phía. Có bao nhiêu cách chia các đỉnh của nó thành hai phía?
:::
