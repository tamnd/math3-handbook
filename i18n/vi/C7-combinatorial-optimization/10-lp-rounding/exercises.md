---
title: "Bài tập"
source: content/C7-combinatorial-optimization/10-lp-rounding/exercises.md
source_hash: "cd4b9a9b"
translator: agent
reviewed_by: ""
---

::: exercise exr:lpro-complete {level=1}
Tìm giá trị của @eq:lpro-cover-program với đồ thị đầy đủ $K_n$, trong đó $n \ge 2$ và mọi trọng số bằng 1. Một phủ đỉnh nhỏ nhất lớn đến mức nào? Điều này nói gì về một chứng minh so sánh một phủ với bài toán quy hoạch?
:::

::: exercise exr:lpro-five-sets {level=1}
Các phần tử là $1, \dots, 6$. Các tập $\{1,2,3\}$, $\{4,5,6\}$, $\{1,2,4,5\}$ và $\{3,6\}$ có chi phí 3 mỗi tập, và $\{6\}$ có chi phí 1. Chạy thuật toán tham lam và tìm các giá. Tìm một phủ rẻ nhất, và dùng một nghiệm đối ngẫu để chứng minh rằng nó rẻ nhất.
:::

::: exercise exr:lpro-three-literals {level=1}
Mọi mệnh đề tuyển có đúng ba literal.

1. Đồng xu cân đối có tỉ số nào?
2. Chứng tỏ rằng ít hơn tám mệnh đề tuyển thì luôn có thể cùng đúng. Tìm tám mệnh đề tuyển mà chỉ bảy mệnh đề có thể đúng.
:::

::: exercise exr:lpro-steiner-cheaper {level=1}
Một hình sao có một tâm và $n \ge 2$ lá, và mỗi cạnh có chi phí 1. Các lá phải được nối với nhau. So sánh một cây Steiner rẻ nhất với một cây khung rẻ nhất của các lá trong bao đóng mêtric, ở đó hai lá có khoảng cách 2.
:::

::: exercise exr:lpro-set-round {level=2}
Cho $x$ là một nghiệm tối ưu của @eq:lpro-set-program, và giả sử mỗi phần tử nằm trong nhiều nhất $f$ tập. Chứng tỏ rằng các tập có $x_i \ge \frac1f$ là một phủ có chi phí nhiều nhất $f L$. Bạn cần một nghiệm tối ưu ở bước nào? Với mỗi $f \ge 1$, hãy tìm một thể hiện mà cách làm tròn này có chi phí đúng bằng $f L$.
:::

::: exercise exr:lpro-set-coins {level=2}
Cho $x$ là một nghiệm tối ưu của @eq:lpro-set-program với $x \le 1$, và gọi $n \ge 2$ là số phần tử. Trong một vòng, lấy mỗi tập $S_i$ với xác suất $x_i$, một cách độc lập.

1. Chứng tỏ rằng xác suất để một phần tử không được phủ trong một vòng nhiều nhất là $\frac1e$.
2. Thực hiện $t = \lceil \ln n \rceil$ vòng độc lập, và lấy mọi tập được chọn. Sau đó, với mỗi phần tử vẫn chưa được phủ, thêm một tập rẻ nhất chứa nó. Chứng tỏ rằng kết quả là một phủ có chi phí kỳ vọng nhiều nhất là $(\lceil \ln n \rceil + 1) L$.
:::

::: exercise exr:lpro-minimal-cover {level=2}
Gọi $C$ là phủ trong @thm:lpro-vertex-cover. Đi qua các đỉnh của nó từ đỉnh cuối đến đỉnh đầu, và bỏ một đỉnh nếu phần còn lại vẫn là một phủ.

1. Chứng tỏ rằng kết quả $C'$ là một phủ mà không thể bỏ đỉnh nào, và $w(C') \le 2 \sum_e y_e$.
2. Dùng $K_n$ để chứng tỏ rằng không hệ số nào dưới 2 đúng cho mọi đồ thị, kể cả sau bước này.
:::

::: exercise exr:lpro-double-tree {level=2}
Cho $R$ là một tập có $k \ge 2$ đỉnh trong một đồ thị liên thông với các chi phí $c \ge 0$. Lấy một cây khung rẻ nhất của $R$ trong bao đóng mêtric và thay các cạnh của nó bằng các đường đi ngắn nhất. Chứng tỏ rằng cách này cho một tập cạnh liên thông có chi phí nhiều nhất bằng $2 - \frac2k$ lần chi phí của một cây Steiner rẻ nhất. Hãy bắt đầu với một hành trình quanh cây Steiner dùng mỗi cạnh hai lần.
:::

::: exercise exr:lpro-tight-forest {level=2}
Cho $k \ge 3$ và $m \ge 3$ là các số nguyên. Các đỉnh bắt buộc $1, \dots, k$ tạo thành một chu trình với chi phí $2m$ cho mỗi cạnh. Một tâm được nối với mỗi đỉnh bắt buộc với chi phí $m + 1$. Mọi đỉnh bắt buộc phải được nối với nhau. Tìm kết quả của @alg:lpro-steiner-forest, giá trị đối ngẫu của nó và giá trị tối ưu. Bạn kết luận gì về tỉ số $2 - \frac2k$?
:::

::: exercise exr:lpro-nonmetric {level=2}
Chứng tỏ rằng mỗi thể hiện của bài toán phủ tập hợp có thể được viết thành một bài toán đặt cơ sở phục vụ không mêtric với cùng giá trị tối ưu. Các phần tử là các khách hàng. Dùng giới hạn cho phủ tập hợp trong Mục 10.9 để kết luận: nếu P $\neq$ NP và $\varepsilon > 0$, thì không thuật toán đa thức nào cho mọi bài toán đặt cơ sở phục vụ có tỉ số $(1 - \varepsilon) \ln n$ với $n$ khách hàng.
:::

::: exercise exr:lpro-dicut {level=2}
Các cung của một đồ thị có hướng không có khuyên có các trọng số $w_a \ge 0$. Ta tìm một tập đỉnh $U$ sao cho các cung từ $U$ đến $V \setminus U$ có tổng trọng số lớn nhất. Viết một bài toán quy hoạch tuyến tính với $x_v$ cho mỗi đỉnh và $z_a$ cho mỗi cung. Sau đó đưa $v$ vào $U$ với xác suất $\frac14 + \frac{x_v}{2}$, một cách độc lập. Chứng tỏ rằng trọng số kỳ vọng ít nhất bằng $\frac12$ giá trị của bài toán quy hoạch.
:::

::: exercise exr:lpro-deletion {level=2}
Một hình sao có tâm $s$. Một cạnh đi đến $t$ và có chi phí 3, và $q$ cạnh khác có chi phí 1. Cặp duy nhất là $(s, t)$. @alg:lpro-steiner-forest mua gì và giữ gì, và giá trị đối ngẫu là bao nhiêu? Nếu không có bước cuối, thương của chi phí và giá trị đối ngẫu có thể là những số nào? Câu nào trong chứng minh của @lem:lpro-degrees sai khi thay $F'$ bằng $F$?
:::

::: exercise exr:lpro-bad-family {level=3}
Cho $k \ge 2$ và $0 < \varepsilon \le 1 - \frac1k$. Tập $\{i\}$ có chi phí $\frac1i$ với $i = 1, \dots, k$, và tập $\{1, \dots, k\}$ có chi phí $1 + \varepsilon$. Tìm phủ tham lam, giá trị tối ưu và giá trị $L$, tất cả kèm chứng minh. Kết luận rằng không thể thay $H_k$ trong @thm:lpro-greedy-set-cover bằng một số nhỏ hơn.
:::

::: exercise exr:lpro-routing {level=3}
Một đồ thị có hướng có $m \ge 2$ cung. Với mỗi cuộc gọi trong $r$ cuộc gọi, cho một danh sách đường đi khác rỗng. Ta chọn một đường đi cho mỗi cuộc gọi, và ta muốn số đường đi được chọn đi qua một cung, tính ở cung có nhiều đường đi nhất, là nhỏ.

1. Cho $X$ là một tổng của các biến ngẫu nhiên độc lập có các giá trị 0 và 1, cho $\mathbb{E}[X] \le \mu$ và $0 < \delta \le 1$. Chứng tỏ rằng $X \ge (1 + \delta) \mu$ có xác suất nhiều nhất là $e^{-\delta^2 \mu / 3}$.
2. Viết bài toán quy hoạch tuyến tính, và gọi $W$ là giá trị của nó. Chọn ngẫu nhiên một đường đi cho mỗi cuộc gọi. Chứng tỏ rằng với $W \ge 6 \ln m$: với xác suất ít nhất là $1 - \frac1m$, không cung nào có nhiều hơn $W + \sqrt{6 W \ln m}$ đường đi.
:::

::: exercise exr:lpro-k-center {level=3 source=gonzalez1985}
Cho $n$ điểm với các khoảng cách thỏa mãn bất đẳng thức tam giác, và một số $k \le n$. Hãy chọn $k$ tâm sao cho khoảng cách lớn nhất từ một điểm đến tâm gần nhất của nó là nhỏ nhất.

1. Bắt đầu với một điểm bất kỳ làm tâm đầu tiên. Lặp đi lặp lại, lấy điểm xa mọi tâm đã chọn nhất làm tâm tiếp theo. Chứng tỏ rằng cách này có tỉ số 2.
2. Chứng tỏ rằng không thuật toán đa thức nào có tỉ số dưới 2 nếu P $\neq$ NP. Hãy dùng các đỉnh và các cạnh của một đồ thị làm các điểm, và chỉ dùng các khoảng cách 1 và 2.
:::

::: exercise exr:lpro-facility-coins {level=4 source=chudakshmoys2003}
Bài tập này chứng minh tỉ số $1 + \frac2e$ cho bài toán đặt cơ sở phục vụ mêtric. Cho $(x, z)$ và $(\alpha, \beta)$ là các nghiệm tối ưu của @eq:lpro-facility-program và @eq:lpro-facility-dual. Đặt $C_j = \sum_i d_{ij} x_{ij}$, và giả sử $\sum_i x_{ij} = 1$ với mỗi $j$.

1. Chứng tỏ rằng có thể tách một địa điểm thành nhiều địa điểm ở cùng một điểm, mỗi địa điểm mang một phần của $z_i$, sao cho $x_{ij} \in \{0, z_i\}$ với mọi cặp. Giá trị không đổi. Chứng tỏ rằng $x_{ij} > 0$ kéo theo $d_{ij} \le \alpha_j$. Gọi $N(j)$ là tập các $i$ có $x_{ij} > 0$.
2. Chọn các *khách hàng đại diện*: lấy khách hàng $j$ có $\alpha_j + C_j$ nhỏ nhất, xóa mọi khách hàng $j'$ có $N(j') \cap N(j) \neq \emptyset$, và lặp lại. Mở đúng một địa điểm trong $N(j)$ cho mỗi khách hàng đại diện $j$, địa điểm $i$ với xác suất $x_{ij}$. Mở mỗi địa điểm ở ngoài các tập này với xác suất $z_i$. Mọi lựa chọn này độc lập. Chi phí mở kỳ vọng là bao nhiêu?
3. Cho $k$ là một khách hàng. Chứng tỏ rằng xác suất để không địa điểm nào của $N(k)$ mở nhiều nhất là $\frac1e$, và trong trường hợp này khoảng cách kỳ vọng từ $k$ đến một địa điểm mở nhiều nhất là $2 \alpha_k + C_k$.
4. Chứng tỏ rằng khoảng cách kỳ vọng từ $k$ đến địa điểm mở gần nhất nhiều nhất là $C_k + \frac2e \alpha_k$, rồi lấy tổng trên mọi khách hàng.
:::

::: exercise exr:lpro-mean-ratios {level=2 compute=true}
Lấy các họ ngẫu nhiên gồm $2n$ tập trên $n$ phần tử như trong Mục 10.9. Tính trung bình của chi phí tham lam và của chi phí sau khi làm tròn, cả hai chia cho $L$, với $n = 5, 10, 20$. Sau đó bỏ những tập không cần thiết khỏi cả hai phủ, và so sánh lại.
:::

::: exercise exr:lpro-lean-cover {level=2 lean=true}
Phát biểu và chứng minh trong Lean bước chính của @thm:lpro-vertex-cover cho một đồ thị đơn hữu hạn. Nếu mỗi đỉnh của $C$ được $y \ge 0$ trả đủ, và không đỉnh nào nhận nhiều hơn trọng số của nó, thì $w(C) \le 2 w(D)$ với mỗi phủ đỉnh $D$.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ đường vành đai với các trọng số 3, 4, 2 và 5 cho một người bạn, và để các con đường trả tiền. Hỏi bạn của bạn vì sao không phương án nào có thể có chi phí dưới 5.
- Một tỉ số 2 nghe có vẻ tồi với một người quản lý. Bạn sẽ đưa ra những con số nào từ một lần chạy, và chúng chứng minh điều gì?
- Khi nào thì để một đồng xu quyết định là công bằng? Bạn có nói cho mọi người biết rằng một phương án đến từ một đồng xu không?
- Dự án: Vẽ một bản đồ các nơi mà bạn đến trong một tuần, chọn ba cặp phải được nối, và cho các hào lớn lên bằng tay. So sánh rừng của bạn với rừng tốt nhất mà bạn tìm được.
