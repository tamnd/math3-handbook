---
title: "Bài tập"
source: content/C7-combinatorial-optimization/05-weighted-matchings/exercises.md
source_hash: "be92ec2e"
translator: agent
reviewed_by: ""
---

::: exercise exr:wmat-two-assignments {level=1}
Ba người cần 2, 3, 5 giờ (người 1), 1, 2, 4 giờ (người 2) và 4, 6, 2 giờ (người 3) cho các việc a, b, c. Hãy chạy phương pháp Hungary. Sau đó dùng các giá vừa có để tìm mọi phép phân công rẻ nhất.
:::

::: exercise exr:wmat-four-towns {level=1}
Chỉ lấy các thị trấn A, B, C và D của bản đồ, với các khoảng cách của chúng. Hãy tìm một cách ghép cặp rẻ nhất và các hình tròn chứng minh điều đó. Làm như thế với A, B, E và H.
:::

::: exercise exr:wmat-blocks {level=1}
Các con phố của một khu phố nhỏ tạo thành một lưới gồm $2 \times 3$ ô vuông. Mỗi cạnh của một ô là một con phố có độ dài 1, nên có 17 con phố và 12 giao lộ. Hành trình ngắn nhất của người đưa thư dài bao nhiêu? Chứng minh rằng không có hành trình nào ngắn hơn.
:::

::: exercise exr:wmat-no-join {level=1}
Cho $G$ có các đỉnh $a, b, c, d$ và hai cạnh $ab$ và $cd$. Chứng minh rằng không có $T$-nối nào với $T = \{a, c\}$, mặc dù $\lvert T \rvert$ chẵn. Với những tập $T$ nào thì có, và khi đó có bao nhiêu?
:::

::: exercise exr:wmat-price-change {level=2}
1. Chứng minh rằng khi phương pháp Hungary thay đổi các giá, tổng $u_i + v_j$ của mỗi cặp $ij$ trong cây vẫn giữ nguyên.
2. Trong một vòng, tổng của mọi giá thay đổi bao nhiêu? Tổng của mọi số $\varepsilon$ trong một lần chạy là bao nhiêu, nếu bạn biết chi phí nhỏ nhất và số nhỏ nhất của mỗi hàng? Hãy kiểm tra câu trả lời với bảng trong Mục 5.2.
:::

::: exercise exr:wmat-bottleneck {level=2}
Người $i$ làm việc $j$ với chất lượng $s_{ij}$. Ta tìm một phép phân công trong đó chất lượng *nhỏ nhất* càng lớn càng tốt. Hãy tìm một phép như thế bằng $O(\log n)$ lần tìm cặp ghép lớn nhất trong một đồ thị hai phía.
:::

::: exercise exr:wmat-greedy-half {level=2}
Cho mọi trọng số đều không âm. Phương pháp tham lam lấy cạnh nặng nhất không có đỉnh chung với các cạnh đã lấy trước đó, chừng nào còn một cạnh như thế. Chứng minh rằng cặp ghép của nó có trọng số ít nhất bằng một nửa trọng số lớn nhất. Chứng minh rằng không có hệ số nào lớn hơn $\frac12$ mà vẫn đúng.
:::

::: exercise exr:wmat-concave {level=2}
Gọi $f(k)$ là trọng số lớn nhất của một cặp ghép có đúng $k$ cạnh. Chứng minh rằng $f(k-1) + f(k+1) \le 2 f(k)$ nếu có một cặp ghép gồm $k + 1$ cạnh. Việc đồ thị là hai phía có quan trọng không?
:::

::: exercise exr:wmat-undirected-path {level=2}
Một đồ thị vô hướng có các cạnh có chi phí âm, nhưng không có chu trình nào có chi phí âm. Cho $s \ne t$ nằm trong cùng một thành phần. Chứng minh rằng mỗi $\{s, t\}$-nối rẻ nhất chứa một đường đi rẻ nhất từ $s$ tới $t$. Bạn tính nó như thế nào?
:::

::: exercise exr:wmat-join-exists {level=2}
Chứng minh rằng $G$ có một $T$-nối khi và chỉ khi $\lvert T \rvert$ chẵn trong mỗi thành phần của $G$. Chứng minh rằng một cây có nhiều nhất một $T$-nối, và mô tả các cạnh của nó.
:::

::: exercise exr:wmat-directed-postman {level=2}
Mọi con phố của một thị trấn đều là phố một chiều, và từ mỗi giao lộ, người ta lái xe tới được mọi giao lộ khác. Các độ dài không âm. Chứng minh rằng có thể tìm một hành trình khép kín ngắn nhất dùng mỗi con phố ít nhất một lần bằng cách giải một bài toán phân công. Một hành trình như thế có thể dùng một con phố ba lần không?
:::

::: exercise exr:wmat-town-cover {level=2}
Dùng @prop:wmat-edge-cover để tìm một phủ cạnh rẻ nhất của bản đồ với cả tám thị trấn. So sánh nó với @ex:wmat-towns.
:::

::: exercise exr:wmat-laminar {level=3}
1. Cho $G$ là đồ thị đầy đủ trên $1, \dots, 6$. Chi phí của một cạnh là số tập trong hai tập $\{1,2,3\}$ và $\{3,4,5\}$ chứa đúng một đầu mút của nó. Hãy tìm một nghiệm đối ngẫu tối ưu trong đó hai tập này có các biến dương.
2. Cho $G$ là một đồ thị bất kỳ có một cặp ghép hoàn hảo. Chứng minh rằng có một nghiệm đối ngẫu tối ưu với tính chất sau: với hai tập bất kỳ có $y_S > 0$, tập này chứa tập kia hoặc chúng không có đỉnh chung. Đừng dùng thuật toán. Hãy cố định một đỉnh và chỉ dùng các tập không chứa đỉnh ấy, rồi làm cho $\sum_S y_S \lvert S \rvert \lvert V \setminus S \rvert$ nhỏ nhất có thể.
:::

::: exercise exr:wmat-negative-join {level=3}
Các chi phí có thể có dấu bất kỳ.

1. Chứng minh @eq:wmat-join-negative và chứng minh rằng phương pháp trong bài tìm được một $T$-nối rẻ nhất.
2. Chứng minh rằng một $T$-nối $J$ là rẻ nhất khi và chỉ khi $c(C \cap J) \le c(C \setminus J)$ với mỗi chu trình $C$.
:::

::: exercise exr:wmat-triangle-inequality {level=3}
Cho $G$ là một đồ thị đầy đủ có số đỉnh $n \ge 4$ chẵn, với các chi phí thỏa $c_{uv} \le c_{uw} + c_{wv}$ với mọi $u, v, w$. Chứng minh rằng mọi chi phí đều không âm. Sau đó chứng minh rằng @alg:wmat-weighted-blossom không bao giờ làm cho một biến $y_v$ trở thành âm. Vậy các hình tròn theo nghĩa thông thường và các hào là đủ.
:::

::: exercise exr:wmat-planar-cut {level=4 source=hadlock1975}
Cho $G = (V, E)$ là một đồ thị phẳng đã vẽ, liên thông, với các trọng số $w$ có dấu bất kỳ. Một lát cắt là một tập $\delta(U)$ với $U \subseteq V$. Trong đồ thị đối ngẫu $G^*$, các đỉnh là các mặt của $G$, và mỗi cạnh $e$ của $G$ cho một cạnh $e^*$ giữa hai mặt ở hai bên của nó. Nó là một khuyên nếu cả hai bên là cùng một mặt.

1. Chứng minh rằng $F \subseteq E$ là một lát cắt khi và chỉ khi mỗi chu trình của $G$ có một số chẵn cạnh trong $F$.
2. Chứng minh rằng điều này đúng khi và chỉ khi $\{ e^* : e \in F \}$ có bậc chẵn tại mỗi mặt, trong đó một khuyên được tính hai lần.
3. Gọi $T$ là tập các mặt có bậc lẻ trong $G^*$. Chứng minh rằng $\max_U w(\delta(U)) = w(E) - \min \{ w(J) : J^* \text{ là một } T\text{-nối của } G^* \}$. Vậy ta có thể tìm một lát cắt có trọng số lớn nhất trong thời gian đa thức.
4. Tìm một lát cắt có tổng độ dài lớn nhất trong bản đồ.
:::

::: exercise exr:wmat-thirty-points {level=2 compute=true}
Chọn 30 điểm ngẫu nhiên trong một hình vuông cạnh 1000, và lấy các khoảng cách làm tròn lên thành số nguyên làm chi phí. Tìm một cặp ghép hoàn hảo rẻ nhất và một nghiệm đối ngẫu tối ưu, rồi kiểm tra cả hai. Có bao nhiêu hào? Vẽ các điểm cùng với các hình tròn và các hào của chúng. Hãy làm lại với các điểm khác, và xem bán kính nhỏ nhất.
:::

::: exercise exr:wmat-lean-duality {level=3 lean=true}
Một cặp ghép hoàn hảo trên một tập hữu hạn $V$ là một ánh xạ $f : V \to V$ với $f(f(v)) = v$ và $f(v) \ne v$ với mỗi $v$. Cho các số $y_v$ và các số $z_S \ge 0$ với một số tập lẻ $S$ thỏa ràng buộc của @eq:wmat-dual với mỗi cạnh của cặp ghép. Chứng minh bằng Lean rằng $2\bigl(\sum_v y_v + \sum_S z_S\bigr) \le \sum_v c(v, f(v))$.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ sáu điểm trên giấy, mỗi bên có ba điểm gần nhau. Nhờ một người bạn tìm các hình tròn chứng minh cách ghép cặp tốt nhất. Sau đó cho bạn ấy xem con hào.
- Các giá, các hình tròn và các hào đều là chứng chỉ. Trong những tình huống nào của cuộc sống, bạn muốn một câu trả lời có kèm một chứng minh như thế?
- Phương pháp Hungary coi mọi giờ như nhau. Bạn sẽ thay đổi điều gì nếu việc một người nhận hết các việc dài là không công bằng?
- Dự án: Lấy một bản đồ các con phố gần nhà bạn. Tìm các giao lộ có số lẻ con phố, và lập một hành trình ngắn nhất qua mọi con phố.
