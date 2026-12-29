---
title: "Miền ổn định và xa hơn nữa"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/08-freu-known.md
source_hash: "1c345f3e"
translator: agent
reviewed_by: ""
---

Cố định một thân $s \ge 0$ và theo dõi các nhóm $\pi_{n+s}(S^n)$ khi $n$ tăng. Phần 1 của @thm:freu-spheres với $k := n + s$ áp dụng được khi $n + s \le 2n - 2$, tức là khi $n \ge s + 2$. Vậy từ $n = s + 2$ trở đi, mọi nhóm của thân này đều đẳng cấu với nhau. Các chỗ $(n, k)$ với $k \le 2n - 2$ tạo thành **miền ổn định** (stable range) của các mặt cầu (@fig:freu-range). Nhóm chung của một thân trong miền này là thân ổn định $\pi^{\mathrm{s}}_s$.

::: figure fig:freu-range {fig=f11-freu-range width=0.7}
Mặt phẳng của $n$ và $k$. Phía dưới đường thẳng $k = n$, mọi nhóm $\pi_k(S^n)$ đều tầm thường. Các chỗ nằm trên hoặc phía dưới đường thẳng $k = 2n - 2$ tạo thành miền ổn định, nơi một bước dọc theo một thân cho một đẳng cấu. Các chỗ ở phía trên đường thẳng $k = 2n - 2$ tạo thành miền không ổn định.
:::

Với các kiểu, cuốn sách này chỉ chứng minh một phần của bảng. Ta có $\pi^{\mathrm{s}}_0 \cong \mathbb{Z}$ theo phần 2 của @thm:freu-spheres, và các nhóm tầm thường ở phía dưới đường chéo theo @exr:freu-below. Hàng $n = 1$ là @cor:scir-circle-groups, và $\pi_3(S^2) \cong \mathbb{Z}$ là @cor:freu-dimension. Các ô khác của @fig:freu-table là các kết quả được trích dẫn về các không gian [@toda1962], trong đó có các thân ổn định $\pi^{\mathrm{s}}_1 \cong \pi^{\mathrm{s}}_2 \cong \mathbb{Z}/2$ và $\pi^{\mathrm{s}}_3 \cong \mathbb{Z}/24$. Không chứng minh nào trong cuốn sách này dùng một ô được trích dẫn.

Bảng cũng cho thấy cận này là chính xác. Trên các thân $s = 1$ và $s = 3$, các nhóm thay đổi từ $n = s + 1$ sang $n = s + 2$, tức là tại $k = 2n - 1$. Ở đó định lý chỉ cho một toàn ánh, và các nhóm được trích dẫn cho thấy toàn ánh đó không phải là đơn ánh.

## Định lý cổ điển

Freudenthal chứng minh định lý cho các mặt cầu vào năm 1938, dưới dạng một định lý về các ánh xạ giữa các mặt cầu [@freudenthal1938]. Ở dạng trong [@hatcher2002, Section 4.2], định lý nói như sau. Cho $X$ là một phức CW $(n-1)$-liên thông. Khi đó ánh xạ treo $\pi_i(X) \to \pi_{i+1}(\Sigma X)$ là một đẳng cấu với $i < 2n - 1$ và là một toàn ánh với $i = 2n - 1$. Với $n$ thay cho $n - 1$, đây là miền của @cor:freu-suspension-groups.

Các sách cổ điển đếm bậc liên thông của một ánh xạ cao hơn một so với cuốn sách này. Một ánh xạ giữa các không gian cho các đẳng cấu trên $\pi_i$ với $i < N$ và một toàn ánh với $i = N$ được gọi là $N$-liên thông ở đó, và nó là $(N - 1)$-liên thông ở đây. Vậy theo cách đánh số cổ điển, $\sigma$ của một không gian $n$-liên thông là $(2n + 1)$-liên thông, như bảng sau @def:trnc-connected ghi lại. Tính liên thông của các kiểu và của các không gian có cùng chỉ số.

Trong G5, xấp xỉ tế bào chỉ ra rằng mỗi ánh xạ $S^k \to S^n$ với $k < n$ đều đồng luân với một ánh xạ hằng (@cor:cell-spheres-homotopy). Đây là kết quả về các không gian ứng với @exr:freu-below. Hai chứng minh thuộc hai loại khác nhau: một chứng minh nói về các không gian, chứng minh kia nói về các kiểu, và từ chứng minh này không suy ra được chứng minh kia.

## Đi xa hơn định lý Freudenthal

Định lý Blakers và Massey so sánh một đối tích thớ với dữ liệu dán của nó. Với một họ kiểu $C(a, b)$ trên $A \times B$ xác định một đối tích thớ, giả sử mỗi $\sum_b C(a, b)$ là $n$-liên thông và mỗi $\sum_a C(a, b)$ là $m$-liên thông. Khi đó ánh xạ từ $C(a, b)$ tới kiểu các đường từ $\mathrm{inl}(a)$ tới $\mathrm{inr}(b)$ là $(n + m)$-liên thông. Hou (Favonia), Finster, Licata và Lumsdaine đã hình thức hóa một chứng minh trong lý thuyết kiểu [@favoniaetal2016]. Với $A := B := \mathbf{1}$ và $C(\star, \star) := X$, đối tích thớ là $\Sigma X$, và khẳng định là $\mathrm{merid}$ là $2n$-liên thông, như trong @thm:freu-freudenthal. Ta dẫn định lý này mà không chứng minh.

Thân $s = 1$ đi vào miền ổn định tại $n = 3$, với nhóm $\pi_4(S^3)$. Brunerie đã chứng minh $\pi_4(S^3) \cong \mathbb{Z}/2$ trong lý thuyết kiểu, trong luận án của ông [@brunerie2016]. Chứng minh của ông là kiến thiết và định nghĩa một số nguyên, gọi là số Brunerie, với $\pi_4(S^3) \cong \mathbb{Z}/n$ cho số nguyên $n$ đó. Ljungström và Mörtberg đã hình thức hóa kết quả này trong Cubical Agda, với một chứng minh mới và ngắn hơn rằng số này là $\pm 2$ [@ljungstrommortberg2023]. Họ cũng tính một biến thể của số này và được $-2$. Cùng với @thm:freu-spheres, điều này cho $\pi_{n+1}(S^n) \cong \mathbb{Z}/2$ với mọi $n \ge 3$, như @exr:freu-stem-one yêu cầu.

Hai bản thảo năm 2026 tiếp tục công việc này. Tính tới lúc viết, chưa bản thảo nào được bình duyệt. Ngày 4 tháng 12 năm 2026, Cagne đăng một chứng minh rằng số Brunerie là $\pm 2$ thông qua bất biến James-Hopf, được hình thức hóa trong Cubical Agda [@cagne2026]. Phần tóm tắt của bản thảo nói rằng chứng minh không dùng vành đối đồng điều và cũng không dùng dãy Gysin. Ngày 9 tháng 11 năm 2026, Kryazhev đăng một phép dựng các nhóm đồng luân tương đối trong lý thuyết kiểu và một chứng minh rằng dãy phổ Serre đối đồng điều có tính nhân [@kryazhev2026]. Phần tóm tắt của bản thảo liệt kê các phép tính vành đối đồng điều của các không gian phân loại và của các không gian vòng của các mặt cầu.

Với các không gian, người ta biết nhiều hơn hẳn. Wang và Xu chỉ ra rằng phần $2$-nguyên sơ của thân ổn định $s = 61$ bằng không [@wangxu2017]. Isaksen, Wang và Xu tính các thân ổn định từ số chiều $0$ tới $90$, với một số điểm chưa chắc chắn mà họ liệt kê [@isaksenwangxu2023]. Không chứng minh nào trong cuốn sách này phụ thuộc vào các kết quả này.

Chương 11 rời các mặt cầu. Chương đó chuyển sang các tiền phạm trù và các phạm trù đơn trị, và chứng minh nguyên lý đồng nhất cấu trúc: các nhóm đẳng cấu thì bằng nhau như các phần tử của kiểu các nhóm, và điều tương tự đúng với các thứ tự và các cấu trúc khác.

::: check chk:freu-known

1. Thân $s = 5$ nằm trong miền ổn định từ $n$ nào trở đi?
2. Một ánh xạ giữa các không gian là $3$-liên thông theo cách đánh số cổ điển. Trong cuốn sách này, nó được gọi thế nào?
3. Cuốn sách này chứng minh những ô nào của @fig:freu-table cho các kiểu?
:::
