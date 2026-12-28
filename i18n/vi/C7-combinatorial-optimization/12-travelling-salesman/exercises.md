---
title: "Bài tập"
source: content/C7-combinatorial-optimization/12-travelling-salesman/exercises.md
source_hash: "49447c5b"
translator: agent
reviewed_by: ""
---

::: exercise exr:trsp-neighbor {level=1}
Dùng bảng khoảng cách trong Mục 12.1 và quy tắc láng giềng gần nhất.

1. Xuất phát ở F và luôn đi đến thị trấn mới gần nhất. Khi có nhiều thị trấn gần như nhau, lấy thị trấn đứng đầu trong bảng chữ cái. Bạn được lộ trình nào, và nó dài bao nhiêu?
2. Xuất phát ở H. So sánh kết quả với các lộ trình tốt nhất của Mục 12.1.
:::

::: exercise exr:trsp-walk {level=1}
Một hành trình khép kín trên bản đồ ghé các thị trấn A, C, F, G, D, E, B, H, B, A.

1. Nó dài bao nhiêu trên các con đường?
2. Các lối tắt cho lộ trình nào, và lộ trình đó dài bao nhiêu?
3. Bắt đầu cùng hành trình khép kín đó ở lần ghé B thứ hai, và lại dùng các lối tắt.
:::

::: exercise exr:trsp-one-tree-bound {level=1}
Tìm một 1-cây rẻ nhất của tám thị trấn với thị trấn đặc biệt D, không có giá. Cận và các bậc là gì? Bạn sẽ tăng giá cho những thị trấn nào?
:::

::: exercise exr:trsp-two-triangles {level=1}
Sáu thị trấn lập thành hai nhóm, mỗi nhóm có ba thị trấn. Chi phí trong một nhóm là 1, và giữa hai nhóm là 10. Tìm một vectơ có các tọa độ nguyên không âm thỏa mãn mọi phương trình bậc và có chi phí nhỏ nhất. Tìm lộ trình tốt nhất. Vectơ của bạn vi phạm bất đẳng thức lát cắt nào?
:::

::: exercise exr:trsp-crossing {level=2}
Các thị trấn là các điểm của mặt phẳng không cùng nằm trên một đường thẳng, và các chi phí là các khoảng cách theo đường thẳng.

1. Hai cạnh $ab$ và $cd$ của một lộ trình không có đầu mút chung, và hai đoạn thẳng $ab$ và $cd$ gặp nhau tại một điểm. Bốn điểm này không cùng nằm trên một đường thẳng. Chứng tỏ rằng lộ trình này không phải là lộ trình ngắn nhất.
2. Chứng tỏ rằng điều đó cũng đúng nếu bốn điểm nằm trên một đường thẳng. *Gợi ý:* Khi đó có một thị trấn nằm bên trong đoạn thẳng của một cạnh khác. Hai thị trấn kề nó trong lộ trình ở đâu?
3. Bây giờ mọi thị trấn nằm trên một đường thẳng. Hãy đưa ra một lộ trình ngắn nhất có hai đoạn thẳng chồng lên nhau mà không có đầu mút chung.
:::

::: exercise exr:trsp-double-tight {level=2}
Cho $n \ge 6$. Thị trấn 0 là tâm, và các thị trấn $1, \dots, n - 1$ nằm trên một đường tròn quanh nó. Chi phí là 1 giữa tâm và mỗi thị trấn khác và giữa hai thị trấn kề nhau trên đường tròn, và là 2 với mọi cặp khác. Chứng tỏ rằng phương pháp của @thm:trsp-double-tree có thể trả về một lộ trình có chi phí $2n - 2$, trong khi $\operatorname{opt} = n$.
:::

::: exercise exr:trsp-upper-bound {level=2}
Cho $n \ge 3$, và cho $x$ là một nghiệm của bài toán nới lỏng theo lộ trình con. Chứng tỏ rằng $x_e \le 1$ với mỗi cạnh $e$. Sau đó cho $n = 5$. Chứng tỏ rằng các phương trình bậc và $0 \le x_e \le 1$ kéo theo mọi bất đẳng thức lát cắt.
:::

::: exercise exr:trsp-half-matching {level=2}
Cho $S$ là một tập có số chẵn đỉnh của một thể hiện mêtric, và cho $M$ là một cặp ghép hoàn hảo rẻ nhất trên $S$.

1. Chứng tỏ rằng $c(M) \le \frac12 \operatorname{sub}$, với mọi tập như vậy chứ không chỉ với các đỉnh lẻ của một cây.
2. Với mỗi số chẵn $n \ge 4$, hãy đưa ra một thể hiện mà $c(M) = \frac12 \operatorname{opt}$.
3. Dùng bốn đỉnh để chứng tỏ rằng phần 1 có thể sai khi không có bất đẳng thức tam giác.
:::

::: exercise exr:trsp-prices {level=2}
Cho $c$ là các chi phí đối xứng bất kỳ, cho $p$ là các giá, và cho $c^p(uv) = c(uv) + p_u + p_v$.

1. Chứng tỏ rằng $c$ và $c^p$ có cùng các lộ trình tốt nhất.
2. Chứng tỏ rằng với một $p$ nào đó, các chi phí $c^p$ thỏa mãn bất đẳng thức tam giác và không âm.
3. Theo phần 2, ta có thể làm cho mỗi thể hiện trở thành mêtric. Vì sao điều này không mâu thuẫn với @prop:trsp-no-ratio?
:::

::: exercise exr:trsp-five {level=2}
Cho $x$ là một góc của đa diện lộ trình con với $n = 5$. Chứng tỏ rằng $x$ là vectơ liên thuộc của một lộ trình. Vậy $\operatorname{sub} = \operatorname{opt}$ khi có năm đỉnh. *Gợi ý:* Dùng @exr:trsp-upper-bound, và xét đồ thị gồm các cạnh với $0 < x_e < 1$.
:::

::: exercise exr:trsp-bottleneck {level=2}
Bây giờ mục tiêu là một lộ trình mà *cạnh đắt nhất* của nó càng rẻ càng tốt. Các chi phí thỏa mãn bất đẳng thức tam giác.

1. Tìm một lộ trình như vậy cho tám thị trấn, có chứng minh.
2. Chứng tỏ rằng không thuật toán đa thức nào cho bài toán này có tỉ số dưới 2 nếu P $\neq$ NP.
3. Cho $T$ là một cây có ít nhất hai đỉnh, và cho $uv$ là một cạnh của $T$. Chứng tỏ rằng có một đường đi từ $u$ đến $v$ qua mọi đỉnh của $T$ mà mỗi bước đi qua nhiều nhất ba cạnh của $T$. Từ đó suy ra rằng có một thuật toán với tỉ số 3.
:::

::: exercise exr:trsp-insertion {level=2 source=rosenkrantzstearnslewis1977}
Chứng tỏ rằng lộ trình của quy tắc chèn gần nhất có chi phí nhiều nhất là $2 c(T)$, trong đó $T$ là một cây khung rẻ nhất. Vậy quy tắc này có tỉ số 2. *Gợi ý:* So sánh các thị trấn mà quy tắc lấy với các bước của thuật toán Prim.
:::

::: exercise exr:trsp-comb {level=3}
Một *cái lược* có một tập $H \subset V$, gọi là cán, và một số lẻ $s \ge 3$ các tập đôi một rời nhau $T_1, \dots, T_s \subset V$, gọi là các răng. Mỗi răng có các đỉnh ở trong $H$ và các đỉnh ở ngoài $H$.

1. Chứng tỏ rằng mỗi lộ trình thỏa mãn bất đẳng thức cái lược
$$ x(\delta(H)) + \sum_{i=1}^{s} x(\delta(T_i)) \ \ge \ 3s + 1 . $$
2. Tìm một cái lược trong đồ thị $G_k$ của @prop:trsp-gap-example mà nghiệm $x$ của bài toán nới lỏng vi phạm bất đẳng thức của nó.
:::

::: exercise exr:trsp-one-end {level=3 source=hoogeveen1991}
Hãy tìm một đường đi rẻ qua mọi đỉnh của một thể hiện mêtric.

1. Chỉ cho trước điểm đầu $s$, còn điểm cuối thì tự do. Sửa thuật toán của @thm:trsp-path để nó có tỉ số $\frac32$, và chứng minh điều này. *Gợi ý:* Bây giờ số đỉnh phải sửa là số lẻ, và một đỉnh trong đó có thể không có bạn ghép.
2. Không cho trước đầu nào. Tìm một thuật toán với tỉ số $\frac32$.
:::

::: exercise exr:trsp-assignment {level=3}
Cho $c \ge 0$ là các chi phí đối xứng cho $n \ge 3$ đỉnh, và xét các phủ chu trình rẻ nhất như trong Mục 12.8.

1. Chứng tỏ rằng có một phủ chu trình rẻ nhất chỉ gồm các chu trình có hai đỉnh và các chu trình có số lẻ đỉnh.
2. Chứng tỏ rằng một phủ chu trình rẻ nhất có chi phí bằng hai lần giá trị nhỏ nhất của $cx$ trên mọi $x \ge 0$ với $x(\delta(v)) = 1$ tại mỗi đỉnh $v$.
3. Dùng phần 2 để chứng minh rằng không phủ nào của tám thị trấn có chi phí dưới 36.
4. Hãy đưa ra một thể hiện mêtric mà mỗi phủ chu trình rẻ nhất có một chu trình ba đỉnh.
:::

::: exercise exr:trsp-cubic {level=4 source=momkesvensson2016}
Cho $G$ là một đồ thị đơn liên thông có $n$ đỉnh, trong đó mỗi đỉnh có ba cạnh và không cạnh nào là cây cầu. Chi phí của hai đỉnh là số cạnh nhỏ nhất giữa chúng. Bài tập này cho một lộ trình có chi phí nhiều nhất là $\frac43 n - \frac23$.

1. Cho $x_e = \frac13$ với mỗi cạnh. Chứng tỏ rằng $x$ nằm trong đa diện cặp ghép hoàn hảo của $G$. Vậy có một cặp ghép hoàn hảo ngẫu nhiên $M$ chứa mỗi cạnh với xác suất $\frac13$.
2. Cho $T$ là một cây của phép tìm kiếm theo chiều sâu với gốc $r$. Các cạnh khác là các *cạnh ngược*, và mỗi cạnh đó nối một đỉnh với một tổ tiên của nó. Chứng tỏ rằng $r$ có một con và hai cạnh ngược. Chứng tỏ rằng mọi đỉnh khác là đầu trên của nhiều nhất một cạnh ngược, và nó có đúng một con nếu nó là đầu trên của một cạnh ngược.
3. Cho $u$ là đầu trên của một cạnh ngược, và cho $e_u$ là cạnh từ $u$ đến con của nó. Cho $R$ là tập gồm mọi cạnh ngược và mọi cạnh $e_u$ này. Chứng tỏ rằng $\lvert R \rvert = n + 1$.
4. Bỏ các cạnh của $M \cap R$ khỏi $G$, và lấy mỗi cạnh của $M \setminus R$ hai lần. Chứng tỏ rằng kết quả liên thông và chỉ có các bậc chẵn.
5. Tính số cạnh kỳ vọng, và hoàn thành chứng minh.
:::

::: exercise exr:trsp-random {level=2 compute=true}
Lấy 60 điểm ngẫu nhiên trong một hình vuông cạnh 1000. Tính ba cận dưới cho lộ trình tốt nhất: cây khung rẻ nhất, phép leo với các 1-cây, và bài toán nới lỏng theo lộ trình con. So sánh chúng với lộ trình của @alg:trsp-christofides trước và sau các phép đổi hai cặp. Bạn nói được gì về lộ trình tốt nhất mà không cần tìm ra nó?
:::

::: exercise exr:trsp-lean-shortcut {level=2 lean=true}
Trong Lean, định nghĩa độ dài của một hành trình được cho bởi một danh sách các điểm trong một không gian giả mêtric. Chứng tỏ rằng một danh sách con không bao giờ cho một hành trình dài hơn. Sau đó suy ra điều tương tự cho các hành trình khép kín có điểm xuất phát cố định. Đây là bước chính của @lem:trsp-shortcut.
:::

## Cùng trao đổi

- *Dạy lại.* Đặt tám đồng xu lên bàn và nhờ một người bạn tìm một chuyến đi vòng ngắn. Sau đó vẽ các hình tròn quanh các đồng xu và cho thấy rằng không chuyến nào có thể ngắn hơn một mức nào đó.
- Một công ty giao hàng nói rằng các tuyến đường của họ là tối ưu. Bạn sẽ yêu cầu được xem những gì?
- Bước từ $\frac32$ xuống $\frac32 - 10^{-36}$ không làm thay đổi một tuyến đường nào trên trái đất. Đó có phải là một kết quả quan trọng không? Bạn tìm được những lý lẽ nào cho mỗi phía?
- Dự án: Chọn mười nơi trong thành phố của bạn và đo thời gian đi giữa chúng, đi bộ hoặc đi xe buýt. Các chi phí có đối xứng không? Chúng có thỏa mãn bất đẳng thức tam giác không? Tìm một chuyến đi vòng tốt và một cận dưới cho nó.
