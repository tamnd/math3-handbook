---
title: "Độ cong không âm"
source: content/G8-riemannian-geometry/09-comparison-theorems/08-rtop-nonnegative.md
source_hash: "76de717f"
translator: agent
reviewed_by: ""
---

Với $K \ge k > 0$, nhóm cơ bản là hữu hạn (@thm:svar-bonnet-myers). Với $K \ge 0$, nó có thể vô hạn, chẳng hạn đối với một xuyến phẳng. Nhưng nó không thể phức tạp.

## Các phần tử sinh ngắn

::: theorem thm:rtop-gromov-generators (Gromov)
Cho $M$ là một đa tạp Riemann đầy đủ, liên thông, có số chiều $n \ge 2$ với $K \ge 0$. Khi đó $\pi_1(M)$ được sinh bởi không quá $3^n$ phần tử.
:::

::: proof
*Kế hoạch: lần lượt chọn các phần tử sinh của nhóm các phép biến đổi phủ, mỗi phần tử ngắn nhất có thể. Theo định lý Toponogov, chúng tạo với nhau các góc ít nhất là $60°$.*

*Cách chọn.* Cho $\pi \colon \tilde{M} \to M$ là phủ phổ dụng (@thm:covr-universal) với mêtric làm cho $\pi$ là một phép đẳng cự địa phương. Nó đầy đủ (@cor:hori-covering-complete) với $K \ge 0$. Nhóm $\Gamma$ các phép biến đổi phủ gồm các phép đẳng cự và đẳng cấu với $\pi_1(M)$ (@thm:covr-deck-group). Cố định $\tilde{p} \in \tilde{M}$ và đặt $|g| = d(\tilde{p}, g\tilde{p})$. Các điểm $g\tilde{p}$ khác nhau với các $g$ khác nhau, và chúng tạo thành một thớ của $\pi$, thớ này đóng và rời rạc. Các hình cầu đóng là compact, nên mỗi hình cầu chỉ chứa hữu hạn điểm trong số đó. Chọn $g_1 \ne 1$ có $|g_1|$ nhỏ nhất. Nếu $g_1, \dots, g_j$ không sinh ra $\Gamma$, hãy chọn $g_{j+1}$ có $|g_{j+1}|$ nhỏ nhất trong mọi phần tử nằm ngoài nhóm con sinh bởi $g_1, \dots, g_j$. Các $g_j$ được gọi là **các phần tử sinh ngắn**.

*Các góc.* Cho $i < j$. Khi đó $|g_i| \le |g_j|$. Phần tử $g_i^{-1} g_j$ cũng không thuộc nhóm con sinh bởi $g_1, \dots, g_{j-1}$. Do đó $d(g_i\tilde{p}, g_j\tilde{p}) = |g_i^{-1} g_j| \ge |g_j|$. Cho $v_i$ là vectơ ban đầu của một đường trắc địa ngắn nhất có tốc độ đơn vị từ $\tilde{p}$ đến $g_i \tilde{p}$, và $\alpha$ là góc giữa $v_i$ và $v_j$. Theo @thm:rtop-toponogov với $k = 0$
$$ |g_j|^2 \le |g_i|^2 + |g_j|^2 - 2|g_i| |g_j| \cos\alpha . $$ {#eq:rtop-sixty}
Vậy $\cos\alpha \le \frac{|g_i|}{2|g_j|} \le \frac12$ và $|v_i - v_j|^2 = 2 - 2\cos\alpha \ge 1$.

*Phép đếm.* Giả sử $m$ phần tử đã được chọn. Các hình cầu mở bán kính $\frac12$ quanh $v_1, \dots, v_m$ trong $T_{\tilde{p}}\tilde{M}$ rời nhau, và tất cả nằm trong hình cầu bán kính $\frac32$ quanh $0$ (@fig:rtop-generators). So sánh các thể tích: $m \, (\frac12)^n \le (\frac32)^n$, nên $m \le 3^n$. Vậy việc chọn dừng lại, và khi đó các $g_j$ sinh ra $\Gamma$.
:::

::: figure fig:rtop-generators {fig=g8-rtop-generators width=1.0}
(a) Dàn sinh bởi $(1, 0)$ và $(0.3, 1.1)$, và các phần tử sinh ngắn $g_1$ và $g_2$ của nó. Cạnh thứ ba của tam giác không ngắn hơn $g_2$, nên góc tại $0$, bằng $74.74°$, ít nhất là $60°$. (b) Phép đếm với $n = 2$: xét các hình tròn bán kính $\frac12$ quanh các vectơ đơn vị tạo với nhau các góc $60°$. Chúng không chồng lên nhau, và tất cả nằm trong hình tròn bán kính $\frac32$.
:::

::: example ex:rtop-lattices (Xuyến phẳng)
Cho $M = \mathbb{R}^n/\Lambda$ với một dàn $\Lambda$ và $\tilde{p} = 0$. Khi đó $\Gamma = \Lambda$, $|g|$ là độ dài thông thường, và $g_1$ là một vectơ ngắn nhất của $\Lambda \setminus \{0\}$. Với $\Lambda = \mathbb{Z}^n$, ta được cơ sở chính tắc, sai khác dấu và thứ tự. Với mười dàn ngẫu nhiên trong $\mathbb{R}^3$, chương trình của ta tìm được ba phần tử sinh ngắn cho mỗi dàn, với các góc nhỏ nhất nằm giữa $63.75°$ và $87.69°$.

Có thể có nhiều hơn $n$ phần tử sinh ngắn. Trong $\mathbb{R}^4$, cho $\Lambda$ là dàn sinh bởi $\mathbb{Z}^4$ và $h = \frac12(1, 1, 1, 1)$. Mọi vectơ của $\Lambda \setminus \{0\}$ có độ dài ít nhất là $1$. Vậy ta có thể chọn $e_1, e_2, e_3, e_4$. Chúng chỉ sinh ra $\mathbb{Z}^4$, và ta có thể lấy $h$ làm phần tử thứ năm. Góc của nó với mỗi $e_i$ là $60°$.
:::

## Ba sự kiện không chứng minh

*Linh hồn.* Cheeger và Gromoll đã chứng minh điều sau [@cheegergromoll1972]. Cho $M$ đầy đủ, liên thông và không compact với $K \ge 0$. Khi đó $M$ có một đa tạp con hoàn toàn trắc địa, compact, không biên $S$, gọi là *linh hồn*, và $M$ vi phôi với phân thớ pháp của $S$. Trên một mặt trụ phẳng, mỗi đường trắc địa đóng $S^1 \times \{s\}$ là một linh hồn. Perelman chứng minh rằng $S$ là một điểm, và do đó $M$ vi phôi với $\mathbb{R}^n$, nếu $K > 0$ với mọi mặt phẳng tại một điểm của $M$ [@wilking2006, Section 3]. Bước đầu tiên của chứng minh định lý đó là @exr:rtop-horoball.

*Các số Betti.* Cho $M$ đầy đủ và liên thông, có số chiều $n$ với $K \ge 0$, và cho $F$ là một trường. Gromov đã chứng minh rằng tổng các số chiều của mọi $H_i(M; F)$ không quá một số $C(n)$ [@gromov1981]. Vậy một tổng liên thông của quá nhiều bản sao của $\mathbb{C}P^2$ không có mêtric nào với $K \ge 0$. Chứng minh dùng các điểm tới hạn của các hàm khoảng cách và định lý Toponogov.

*Độ cong Ricci.* Cho $M$ đầy đủ và chỉ có $\operatorname{Ric} \ge 0$. Milnor phỏng đoán rằng $\pi_1(M)$ hữu hạn sinh. Bruè, Naber và Semola tìm được một đa tạp đầy đủ có số chiều $7$ với $\operatorname{Ric} \ge 0$ và $\pi_1(M) = \mathbb{Q}/\mathbb{Z}$ [@bruenabersemola2025]. Nhóm này không hữu hạn sinh, nên @thm:rtop-gromov-generators sai đối với $\operatorname{Ric}$.

::: check chk:rtop-nonnegative
1. Cho $M$ đầy đủ, liên thông và phẳng, có số chiều $2$. Nhóm $\pi_1(M)$ có thể có bao nhiêu phần tử sinh ngắn đối với mặt phẳng, mặt trụ và một xuyến?
2. Chứng minh dùng việc các $g_j$ được chọn ngắn nhất có thể ở đâu?
3. Tại sao chứng minh dùng phủ phổ dụng mà không dùng các vòng kín trong $M$?
:::
