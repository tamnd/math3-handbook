---
title: Lời giải
source: content/D1-discrete-mathematics/13-colorings-planar/solutions.md
source_hash: "81bbd4b0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:col-colorings
1. $\chi(C_6) = 2$. Các màu $1, 2, 1, 2, 1, 2$ theo vòng cho một cách tô 2 màu, và chu trình có một cạnh, nên một màu là không đủ.
2. $\omega(K_{3,4}) = 2$, vì đồ thị có cạnh nhưng không có tam giác. $\alpha(K_{3,4}) = 4$: mỗi đỉnh của một phía được nối với mỗi đỉnh của phía kia, nên một tập độc lập nằm trong một phía, và phía lớn hơn có 4 đỉnh.
3. Nó cho $\chi(G) \ge 10/3$, nên $\chi(G) \ge 4$.
:::

::: answer chk:col-greedy
1. Theo thứ tự $1, 4, 2, 3$, các đỉnh 1 và 4 nhận màu 1, đỉnh 2 nhận màu 2, và đỉnh 3 thấy các màu 2 và 1 nên nhận màu 3. Vậy thuật toán tham lam dùng 3 màu. Thứ tự $1, 2, 3, 4$ cho các màu $1, 2, 1, 2$.
2. Nó cho $\chi \le 3 + 1 = 4$.
3. Các số hạng là $\min(7, 1) = 1$, $\min(7, 2) = 2$ và $\min(3, i) = 3$ với $i \ge 3$. Cận là 3.
:::

::: answer chk:col-bipartite
1. $C_{100}$ tô được bằng 2 màu, vì 100 chẵn. $C_{101}$ thì không, vì nó là một chu trình lẻ.
2. Một hình vuông cùng cả hai đường chéo là $K_4$, nên sắc số của nó là 4.
3. Tâm có khoảng cách 0 và nhận màu 1, và cả năm đỉnh trên vành có khoảng cách 1 và nhận màu 2. Mỗi cạnh trên vành nối hai đỉnh màu 2, và cùng với tâm nó khép thành một tam giác.
:::

::: answer chk:col-brooks
1. Nó liên thông, không đầy đủ và không phải là một chu trình, nên $\chi \le \Delta = 4$.
2. Mọi đỉnh của $C_5$ có bậc $2 = \Delta$, nên không có đỉnh $r$ nào có bậc nhỏ hơn. Thật vậy $\chi(C_5) = 3 > \Delta$.
3. Đồ thị đầy đủ $K_4$.
:::

::: answer chk:col-plane
1. $f = 2 - 10 + 15 = 7$.
2. Tổng các độ dài bằng $16 = 2e$, nên $e = 8$.
3. Không. Một đồ thị liên thông có 5 đỉnh và 4 cạnh là một cây, và @thm:euler-formula cho $f = 2 - 5 + 4 = 1$.
:::

::: answer chk:col-nonplanar
1. $K_6$ liên thông với $v = 6$ và $e = 15$, nhưng $3v - 6 = 12 < 15$.
2. Nhiều nhất $2 \cdot 10 - 4 = 16$ cạnh.
3. Có. Đặt bốn đỉnh của một phía trên một đường thẳng nằm ngang, một đỉnh của phía kia ở phía trên và một đỉnh ở phía dưới, và nối mỗi đỉnh trong hai đỉnh đó với bốn đỉnh kia bằng các đoạn thẳng.
:::

::: answer chk:col-five-colors
1. Các đỉnh kề dùng các màu 1, 2, 3 và 4, nên $v$ nhận màu 5.
2. Các đỉnh $v_1$ và $v_3$ không đứng cạnh nhau quanh $v$. Vậy một chu trình qua $v$, $v_1$ và $v_3$ có $v_2$ ở một phía và $v_4$, $v_5$ ở phía kia.
3. Một đỉnh bậc 5 có thể có năm đỉnh kề với năm màu khác nhau, và khi đó không màu nào trong năm màu còn trống. Chứng minh cần sáu màu để luôn còn lại một màu.
:::

::: answer chk:col-edge
1. $\chi'(K_6) = 5$. Với $m = 5$ và $\infty = 5$, vòng 0 gồm $\{0, 5\}$ và các cặp có $i + j \equiv 0 \pmod 5$: $\{1, 4\}$ và $\{2, 3\}$.
2. $\chi'(C_7) = 3$ và $\chi'(K_7) = 7$, theo @prop:col-round-robin.
3. Theo @eq:col-index-lower chỉ số sắc của nó ít nhất bằng 5. Theo @thm:col-vizing nó bằng $\Delta$ hoặc $\Delta + 1$, trong đó $\Delta \ge 5$.
:::

## Bài tập

::: solution exr:col-small-graphs
1. $\chi(K_{2,3}) = 2$: tô một phía màu 1 và phía kia màu 2. Đồ thị có một cạnh.
2. $\chi(W_6) = 3$: tô vành bằng $1, 2, 1, 2, 1, 2$ và tâm bằng 3. Tâm và một cạnh trên vành tạo thành một tam giác.
3. $\chi = 3$. Các màu $1, 2, 1, 2, 3$ trên các đỉnh ngoài $0, \dots, 4$ và $2, 1, 3, 3, 2$ trên các đỉnh trong $5, \dots, 9$ cho một cách tô 3 màu: hãy kiểm tra năm cạnh ngoài, năm cạnh trong và năm nan hoa. Chu trình ngoài là một chu trình độ dài 5, nên hai màu là không đủ.
4. Trong phần bù của $C_5$, mỗi đỉnh $i$ được nối với $i + 2$ và $i + 3$ modulo 5. Vậy phần bù là chu trình $0, 2, 4, 1, 3$, một $C_5$, và sắc số của nó là 3.
:::

::: solution exr:col-greedy-run
1. Theo thứ tự $1, \dots, 6$ các màu là $1, 2, 3, 1, 2, 3$: ba màu. Theo thứ tự $5, 6, 4, 1, 2, 3$ đỉnh 5 nhận màu 1, rồi 6 nhận 2, 4 nhận 3, 1 nhận 1 và 2 nhận 2. Đỉnh 3 thấy các màu 1, 2 và 3 trên 1, 2 và 4, nên nó nhận màu 4: bốn màu.
2. $\chi(G) = 3$. Tam giác $1, 2, 3$ cần ba màu, và thứ tự thứ nhất cho một cách tô 3 màu.
3. Các bậc là $2, 2, 3, 3, 2, 2$, nên thứ tự là $3, 4, 1, 2, 5, 6$. Các số hạng của @eq:col-welsh-powell là $1, 2, 3, 3, 3, 3$, và cận là 3.
:::

::: solution exr:col-euler-check
1. Tổng độ dài các mặt là $3f = 2e$, và $v - e + f = 2$ với $v = 8$. Vậy $8 - e + \frac{2e}{3} = 2$, và điều này cho $e = 18$ và $f = 12$.
2. $v = 2 + e - f = 2 + 12 - 5 = 9$.
3. Một đáp án: một hình vuông $1, 2, 3, 4$ với đường chéo $13$, và một đỉnh 5 ở bên ngoài nối với 1 và 2. Các mặt là các tam giác $1, 2, 3$ và $1, 3, 4$ và $1, 2, 5$, và mặt ngoài có biên $1, 5, 2, 3, 4$. Các độ dài là $3 + 3 + 3 + 5 = 14 = 2 \cdot 7$, và $5 - 7 + 4 = 2$.
:::

::: solution exr:col-edge-small
1. Đường đi có $\Delta = 2$, và các màu $1, 2, 1, 2, 1$ lần lượt trên năm cạnh của nó cho một cách tô màu cạnh. Vậy $\chi' = 2$.
2. $\chi'(K_4) = 3$: ba cặp ghép hoàn hảo $\{12, 34\}$, $\{13, 24\}$ và $\{14, 23\}$ là các lớp màu. $\chi'(K_5) = 5$ theo @prop:col-round-robin.
3. $\chi'(K_{2,3}) = 3$. Hai đỉnh $a, b$ của phía nhỏ có bậc 3, nên $\chi' \ge 3$. Với phía kia là $\{0, 1, 2\}$, cho cạnh $aj$ màu $j + 1$ và cạnh $bj$ màu $(j + 1 \bmod 3) + 1$.
4. Tâm có bậc 4, nên $\chi'(W_4) \ge 4$. Đặt tên các đỉnh trên vành theo thứ tự là $r_1, \dots, r_4$. Cho nan hoa tới $r_i$ màu $i$, và các cạnh trên vành $r_1 r_2$, $r_2 r_3$, $r_3 r_4$, $r_4 r_1$ các màu 3, 4, 1, 2. Đây là một cách tô màu cạnh, nên $\chi'(W_4) = 4$.
:::

::: solution exr:col-euler-components
1. Ta dùng quy nạp theo $e$. Nếu $e = 0$, đồ thị là $v$ điểm, $k = v$ và $f = 1$, và $v - 0 + 1 = 1 + k$. Cho $e \ge 1$. Nếu $G$ có một chu trình, bỏ một cạnh của một chu trình như trong chứng minh của @thm:euler-formula: $e$ và $f$ giảm 1, và $k$ giữ nguyên, vì hai đầu mút vẫn được nối với nhau. Nếu $G$ không có chu trình, một thành phần liên thông nào đó là một cây có một cạnh, và nó có một lá $x$. Bỏ cạnh tại $x$ nhưng giữ $x$ như một đỉnh. Các mặt không thay đổi, theo lập luận trong chứng minh của định lý, và $x$ trở thành một thành phần liên thông riêng. Vậy $e$ giảm 1 và $k$ tăng 1, và $v - (e - 1) + f = 1 + (k + 1)$ cho $v - e + f = 1 + k$. Chỗ thay đổi so với trường hợp liên thông là việc bỏ một cạnh tại lá bây giờ thêm một thành phần liên thông, trong khi trước đó ta bỏ chính lá đó.
2. Cho các thành phần liên thông là $H_1, \dots, H_k$, với $v_i$ đỉnh và $e_i$ cạnh. Mỗi thành phần là phẳng. Nếu $v_i \ge 3$ thì $e_i \le 3v_i - 6 \le 3v_i$ theo @prop:planar-edge-bound. Nếu $v_i \le 2$ thì $e_i \le 1$, và lại có $e_i \le 3v_i$. Nếu có một $H_i$ với $v_i \ge 3$, cộng lại: $e \le (3v_i - 6) + \sum_{j \ne i} 3v_j = 3v - 6$. Nếu mọi thành phần liên thông có nhiều nhất 2 đỉnh thì $e \le v/2$, và $v/2 \le 3v - 6$ với $v \ge 3$.
:::

::: solution exr:col-petersen-nonplanar
1. Vẽ $G$ và cho nó có $f$ mặt. Vì $G$ liên thông và có một chu trình, biên của mỗi mặt chứa một chu trình, nên mỗi mặt có độ dài ít nhất $g$. Tổng các độ dài bằng $2e$, nên $gf \le 2e$. Với $f = 2 - v + e$ từ @thm:euler-formula ta được $g(2 - v + e) \le 2e$, nên $(g - 2)e \le g(v - 2)$, và đó là điều cần chứng minh.
2. Với $g = 3$ cận là $3(v - 2) = 3v - 6$. Với $g = 4$ cận là $2(v - 2) = 2v - 4$, và một đồ thị không có tam giác mà có một chu trình thì có chu vi vòng ít nhất 4.
3. Nếu đồ thị Petersen là phẳng, phần 1 sẽ cho $15 \le \frac{5}{3} \cdot 8 = \frac{40}{3} < 14$. Điều này sai, nên nó không phẳng.
:::

::: solution exr:col-random-orders
Một lần chạy với 10000 thứ tự ngẫu nhiên, mỗi thứ tự lấy từ một bộ sinh có hạt giống, cho các số đếm sau; các số của bạn sẽ khác một chút.

1. Với đồ thị vương miện có các đỉnh được đánh số $a_1, \dots, a_m, b_1, \dots, b_m$, thứ tự Welsh-Powell chính là cách đánh số này, vì mọi bậc bằng nhau, và nó cho ngay 2 màu. Một thứ tự ngẫu nhiên cho 2 màu trong khoảng 75, 87 và 94 phần trăm số lần thử với $m = 4, 8, 16$. Vậy 100 thứ tự ngẫu nhiên tìm được 2 màu.
2. Một thứ tự ngẫu nhiên cho 3 màu trên đồ thị Petersen trong khoảng 87 phần trăm số lần thử, và 4 màu trên đồ thị Grötzsch trong khoảng 98 phần trăm.
3. Ta đã thử ba đồ thị ngẫu nhiên có 50 đỉnh. Ở đó $\Delta + 1$ là 32, 32 và 30, và cận @eq:col-welsh-powell lần nào cũng là 25. Thứ tự Welsh-Powell dùng 12, 12 và 11 màu, và thứ tự tốt nhất trong 100 thứ tự ngẫu nhiên dùng 11 màu. Các cận từ bậc cao hơn nhiều so với những gì thuật toán tham lam tìm được.
:::

::: solution exr:col-lean-cycle
1. Áp dụng định lý với `n = 7`; các điều kiện phụ `2 ≤ 7` và `Odd 7` được quyết định bằng tính toán:

```lean
example : (SimpleGraph.cycleGraph 7).chromaticNumber = 3 := by
  apply SimpleGraph.chromaticNumber_cycleGraph_of_odd <;> decide
```

2. Đồ thị đầy đủ trên `Fin 5` tô được bằng 5 màu theo `SimpleGraph.colorable_of_fintype`, vì `Fin 5` có 5 phần tử, và một đồ thị con thừa hưởng cách tô màu đó:

```lean
example (G : SimpleGraph (Fin 5)) (h : G ≤ SimpleGraph.completeGraph (Fin 5)) :
    G.Colorable 5 := by
  simpa using (SimpleGraph.colorable_of_fintype (SimpleGraph.completeGraph (Fin 5))).mono_left h
```

3. Nhận xét nói rằng một cách tô màu $G$ khi thu hẹp cho một cách tô màu mỗi đồ thị con $H$, nên $\chi(H) \le \chi(G)$. Phần 2 là sự kiện này với $G = K_5$ và $\chi(K_5) \le 5$.
:::

::: hint exr:col-lean-bipartite
Với phần 2, hãy dựng đường đi `0 → 1 → 2 → 0` bằng `SimpleGraph.Walk.cons` và `SimpleGraph.Walk.nil`, chứng minh mỗi quan hệ kề bằng `decide`, và chứng minh rằng độ dài 3 của nó là lẻ bằng `⟨1, rfl⟩`. Với phần 3, dùng quy nạp mạnh theo độ dài: nếu một đường đi khép kín lặp lại một đỉnh ở chỗ khác ngoài hai đầu, nó tách thành hai đường đi khép kín ngắn hơn, và một trong hai có độ dài lẻ.
:::

::: hint exr:col-degeneracy
Với phần 1, cho $u_n$ là một đỉnh có bậc nhỏ nhất trong $G$, $u_{n-1}$ là một đỉnh như vậy trong $G - u_n$, và cứ thế. Tô màu tham lam theo thứ tự $u_1, \dots, u_n$: khi $u_i$ được tô, các đỉnh kề đã được tô của nó nằm trong số $u_1, \dots, u_{i-1}$, và trong đồ thị trên các đỉnh này cùng $u_i$, bậc của nó nhiều nhất là $d$. Với phần 2, mỗi đồ thị con của một đồ thị phẳng là phẳng, nên @cor:col-degree-five áp dụng được cho nó.
:::

::: hint exr:col-five-color
Với phần 3, các đỉnh của $C$ khác $v$ có các màu 1 và 3, trong khi $v_2$ và $v_4$ có các màu 2 và 4. Với phần 5, mỗi bước của phép quy nạp tìm một đỉnh bậc nhiều nhất 5 và thực hiện nhiều nhất một lần tìm kiếm một xích; lần tìm kiếm đó tốn một hằng số nhân với $n + m$.
:::

::: hint exr:col-platonic
Với phần 3, $\frac1p + \frac1q > \frac12$ với $p, q \ge 3$ buộc $\min(p, q) = 3$ và $\max(p, q) \le 5$. Với phần 4, cho quả bóng có $a$ ngũ giác và $b$ lục giác. Khi đó $f = a + b$, $2e = 5a + 6b$ và $3v = 2e$; hãy thay các đẳng thức này vào công thức Euler.
:::

::: hint exr:col-konig-edge
Với phần 1, một tập $S$ các đỉnh ở một phía gửi $d\lvert S \rvert$ cạnh tới các đỉnh kề của nó, và mỗi đỉnh kề nhận nhiều nhất $d$ cạnh trong số đó, nên $S$ có ít nhất $\lvert S \rvert$ đỉnh kề. Hai phía có cùng cỡ, vì cả hai đều có $e/d$ đỉnh. Với phần 2, bỏ một cặp ghép hoàn hảo để lại một đồ thị hai phía $(d - 1)$-chính quy.
:::

::: hint exr:col-mycielski
Với phần 2, một tam giác không thể chứa $z$ và một đỉnh $x_j$, vì $z$ chỉ có các đỉnh kề $y_i$, và không có hai đỉnh $y_i$ nào được nối với nhau. Một tam giác $y_i x_j x_k$ sẽ cho tam giác $x_i x_j x_k$ trong $G$. Với phần 4, $y_i$ được nối với mọi đỉnh kề $x_j$ của $x_i$ trong $G$, nên màu của nó khác màu của chúng. Ngoài ra không $y_i$ nào có màu $k$, vì $y_i$ được nối với $z$.
:::
