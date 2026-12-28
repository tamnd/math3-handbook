---
title: "Bài tập"
source: content/F13-proof-theory/10-second-order-arithmetic/exercises.md
source_hash: "929d8183"
translator: agent
reviewed_by: ""
---

::: exercise exr:soar-five-sums {level=1}
Trên chính số của chúng, chương trình 0 dừng sau 4 bước, chương trình 1 dừng sau 1 bước, chương trình 2 không bao giờ dừng, còn các chương trình 3 và 4 dừng sau 2 bước. Tính các tổng $c_0, \dots, c_4$ của @eq:soar-specker. Chương trình 3 vào tổng ở giai đoạn nào, và vì sao không sớm hơn?
:::

::: exercise exr:soar-primes {level=1}
Chỉ ra rằng $\mathsf{RCA}_0$ chứng minh sự tồn tại của tập các số nguyên tố. Sau đó cho trước một tập $Y$. Theo cùng cách ấy, bạn có được tập nào trong hai tập “mọi số nguyên tố trong $Y$” và “mọi $n$ sao cho có một số nguyên tố nào đó trong $Y$ lớn hơn $n$”?
:::

::: exercise exr:soar-four-families {level=1}
Những họ nào sau đây là iđêan Turing?

1. Các tập hữu hạn và các tập có phần bù hữu hạn.
2. Mọi $Y$ sao cho $Y$ hoặc phần bù của nó là c.e.
3. Mọi $Y$ với $Y \le_T \emptyset'$.
4. Mọi $Y$ với $Y \le_T A$ hoặc $Y \le_T B$, trong đó $A$ và $B$ là các tập của @thm:tdeg-kleene-post.
:::

::: exercise exr:soar-total {level=1}
Chỉ ra rằng mỗi ω-mô hình của $\mathsf{ACA}_0$ chứa tập mọi $e$ sao cho $P_e$ dừng trên *mọi* đầu vào. Sau đó chỉ ra rằng có một ω-mô hình của $\mathsf{WKL}_0$ không chứa tập này.
:::

::: exercise exr:soar-chain {level=2}
Cho $\mathcal{S}_0 \subseteq \mathcal{S}_1 \subseteq \mathcal{S}_2 \subseteq \dots$ là các iđêan Turing. Chỉ ra rằng hợp của chúng là một iđêan Turing. Nếu mỗi $\mathcal{S}_i$ là một mô hình của $\mathsf{WKL}_0$ thì hợp ấy có phải cũng là một mô hình như vậy không?
:::

::: exercise exr:soar-composition {level=2}
Chứng minh trong $\mathsf{RCA}_0$: nếu $f$ và $g$ là các hàm thì có một hàm $h$ sao cho $h(n) = g(f(n))$ với mọi $n$. Viết ra hai công thức cho tiên đề nội hàm.
:::

::: exercise exr:soar-intermediate-value {level=2}
Trong bài tập này và trong @exr:soar-maximum, một *hàm liên tục* $F$ trên $[0, 1]$ được cho bởi hai thứ. Thứ nhất là một số thực $F(a)$ với mỗi số hữu tỉ $a$ thuộc $[0, 1]$, tất cả được cho chung dưới dạng một hàm hai đối số. Thứ hai là một hàm $\mu$ với

$$ |a - b| \le 2^{-\mu(k)} \; \rightarrow \; |F(a) - F(b)| \le 2^{-k} . $$ {#eq:soar-modulus}

(Các mã của hàm liên tục trong sách của Simpson tổng quát hơn.) Với một số thực $x$ thuộc $[0, 1]$, giá trị $F(x)$ là số thực $y$ sao cho $|y - F(a)| \le 2^{-k}$ với mọi $k$ và mọi số hữu tỉ $a$ mà $|x - a| \le 2^{-\mu(k)}$. Lý thuyết $\mathsf{RCA}_0$ chứng minh rằng số này tồn tại.

Giả sử $F(0) < 0 < F(1)$. Chứng minh trong $\mathsf{RCA}_0$ rằng $F(x) = 0$ với một $x$ nào đó. *Gợi ý.* Trước hết, giả sử $F(a) = 0$ với một số hữu tỉ $a$ nào đó. Trong trường hợp còn lại, một chương trình tìm được dấu của mỗi $F(a)$. Không chương trình nào cho bạn biết bạn đang ở trường hợp nào, và chứng minh không cần một chương trình như vậy.
:::

::: exercise exr:soar-pigeonhole {level=2}
Chứng minh trong $\mathsf{RCA}_0$: nếu $f$ là một hàm chỉ nhận các giá trị 0 và 1 thì có một tập $H$ không có phần tử lớn nhất mà trên đó $f$ là hằng. Chứng minh của bạn cũng phải dùng được cho 3 màu. Điều gì không ổn nếu số màu $k$ là một biến (xem @ex:frag-pigeonhole)?
:::

::: exercise exr:soar-arithmetical-sets {level=2}
Chỉ ra rằng các tập số học, tức là các tập mà một công thức của $\mathcal{L}_A$ định nghĩa trong $\mathbb{N}$, tạo thành một ω-mô hình của $\mathsf{ACA}_0$, và mỗi ω-mô hình của $\mathsf{ACA}_0$ chứa tất cả các tập ấy.
:::

::: exercise exr:soar-separation {level=2}
Cho $f$ và $g$ là các hàm sao cho $f(i) \ne g(j)$ với mọi $i$ và $j$. Chứng minh trong $\mathsf{WKL}_0$ rằng có một tập $X$ chứa mọi giá trị của $f$ và không chứa giá trị nào của $g$. Lý thuyết $\mathsf{RCA}_0$ có chứng minh được điều này không?
:::

::: exercise exr:soar-one-path {level=2}
Cho $T$ là một cây 0-1 vô hạn tính được có đúng một đường đi. Chỉ ra rằng đường đi này tính được. Chương trình của bạn thất bại ở đâu đối với cây của @thm:soar-kleene-tree?
:::

::: exercise exr:soar-least-upper-bound {level=2}
Chỉ ra rằng trên $\mathsf{RCA}_0$, lý thuyết $\mathsf{ACA}_0$ tương đương với mệnh đề: mỗi dãy số thực có cận trên thì có cận trên nhỏ nhất.
:::

::: exercise exr:soar-low-sets {level=3}
Cho $X$ là một tập bậc thấp.

1. Chỉ ra rằng mỗi tập c.e. trong $X$ đều tính được từ $\emptyset'$.
2. Tìm một tập c.e. trong $\emptyset'$ và không tính được từ $\emptyset'$. Từ đó kết luận một lần nữa rằng $X$ không ở trên bài toán dừng.
3. Giả sử $\emptyset' \le_T X \oplus Y$. Chỉ ra rằng $Y$ không tính được từ $X$.
:::

::: exercise exr:soar-avoid {level=3}
Cho $C$ là một tập không tính được, và cho $T$ là một cây 0-1 vô hạn tính được. Chỉ ra rằng $T$ có một đường đi $P$ với $C \not\le_T P$. *Gợi ý.* Làm cho cây thưa dần như trong @thm:soar-low-basis. Với chương trình $e$, hãy hỏi xem có một $n$ nào đó sao cho còn lại vô hạn nút $\sigma$ mà trên đó $e$ không đưa ra câu trả lời đúng $C(n)$ trong vòng $|\sigma|$ bước hay không. Nếu không có $n$ nào như vậy, hãy tính $C$.
:::

::: exercise exr:soar-quarters {level=3}
Chứng minh bổ đề König yếu từ định lý Heine và Borel bằng một phủ khác. Chia mỗi đoạn thành bốn phần tư. Chữ số 0 lấy phần tư thứ hai, và chữ số 1 lấy phần tư thứ ba. Phủ này gồm phần tư đầu và phần tư cuối của đoạn ứng với mỗi nút, và các đoạn của những dãy nằm ngay bên ngoài cây. Mỗi đoạn trong số đó được nới thêm ở cả hai phía, mỗi phía một phần tư độ dài của nó. Điểm nào vẫn chưa được phủ nếu $T$ có một nút trên mức $m$? Phần tư thứ hai và phần tư thứ ba có một điểm chung. Vậy bạn đi theo một số thực $x$ như thế nào trong $\mathsf{RCA}_0$?
:::

::: exercise exr:soar-maximum {level=4 source=simpson2009}
Cho $F$ là một hàm liên tục trên $[0, 1]$, được cho như trong @exr:soar-intermediate-value. Ta chỉ ra trong $\mathsf{WKL}_0$ rằng có một $x$ sao cho $F(y) \le F(x)$ với mọi $y$.

1. Trong $\mathsf{RCA}_0$, cho $m_k$ là giá trị lớn nhất của $F(a)$ với $a = i \cdot 2^{-\mu(k)}$. Chỉ ra rằng các số $m_k$ có một giới hạn $M$ với $|M - m_k| \le 2^{-k}$, và $F(y) \le M$ với mọi $y$.
2. Với một số thực $z$, gọi $z_j$ là phân số thứ $j$ của nó. Cho $a_j$ là đầu mút trái của $I_\rho$, trong đó $\rho$ gồm $\mu(j)$ chữ số đầu tiên của $\sigma$. Cho $T$ là tập mọi $\sigma$ sao cho $F(a_j)_j \ge M_j - 4 \cdot 2^{-j}$ với mọi $j \le |\sigma|$ mà $\mu(j) \le |\sigma|$. Chỉ ra rằng $T$ là một cây vô hạn.
3. Lấy một đường đi, và chỉ ra rằng số thực $x$ của nó có $F(x) = M$.
4. Bây giờ chỉ ra, trên $\mathsf{RCA}_0$, rằng định lý về giá trị lớn nhất kéo theo bổ đề König yếu. *Gợi ý.* Giả sử $T$ không có đường đi nào, và cho $(a_i, b_i)$ là phủ trong chứng minh của @thm:soar-heine-borel. Hàm $\sum_i 2^{-i} \max(0, \min(x - a_i, b_i - x))$ dương ở khắp nơi. Nếu $T$ vô hạn thì hàm này không có giá trị nhỏ nhất.
:::

::: exercise exr:soar-register-tree {level=2 compute=true}
Dùng gói của @sec:soar-computing, liệt kê các mức từ 0 đến 12 của cây Kleene cho các chương trình thanh ghi. Trên mức 12, chữ số nào là tự do, và vì sao? Mức 23 có bao nhiêu nút? (Hàm `Level` dừng ở mức 16, nên bạn phải suy nghĩ.)
:::

::: exercise exr:soar-lean-konig {level=3 lean=true}
Cho `T : Set (List Bool)`. Giả sử `l.take n ∈ T` với mọi `l ∈ T` và mọi `n`, và `T` có một danh sách với mỗi độ dài. Chứng minh trong Lean rằng có một hàm `P : ℕ → Bool` sao cho `List.ofFn (fun i : Fin n => P i) ∈ T` với mọi `n`. *Gợi ý.* Bổ đề König có trong Mathlib dưới tên `exists_seq_covby_of_forall_covby_finite`, cho các thứ tự. Phiên bản `exists_seq_forall_proj_of_forall_finite` cho một dãy các kiểu hữu hạn dễ dùng hơn ở đây.
:::
