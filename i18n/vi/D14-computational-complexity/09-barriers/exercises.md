---
title: "Bài tập"
source: content/D14-computational-complexity/09-barriers/exercises.md
source_hash: "50424cb3"
translator: agent
reviewed_by: ""
---

::: exercise exr:barr-nl-conl {level=1}
Chỉ ra rằng $\mathrm{NL}^A = \mathrm{coNL}^A$ với mỗi tập $A$, với các máy của @def:barr-relativizing. Dòng nào của chứng minh @thm:spcx-immerman-szelepcsenyi dùng lời sấm, và vì sao nó dùng việc băng câu hỏi được tính vào không gian?
:::

::: exercise exr:barr-p-poly {level=1}
Chỉ ra rằng $\mathrm{P}^A \subseteq \mathrm{P/poly}^A$ với mỗi tập $A$, trong đó các mạch của $\mathrm{P/poly}^A$ có các cổng cho $A$ như trong @def:barr-relativizing. Từ hỏi có thể có độ dài bất kỳ, không quá cận thời gian. Mạch xử lý điều này như thế nào?
:::

::: exercise exr:barr-count-tables {level=1}
(a) Có bao nhiêu bảng chân trị của $n$ biến? (b) Có bao nhiêu hàm của hai biến phụ thuộc vào cả hai biến? (c) Một tính chất là lớn với hằng số $c = 1$. Với $n = 10$ đủ lớn, nó chứa ít nhất bao nhiêu hàm của $10$ biến?
:::

::: exercise exr:barr-and {level=1}
Cho $f(x_1, x_2) = x_1 \wedge x_2$. (a) Tìm mở rộng đa tuyến tính của nó trên $\mathbb{F}_5$ và giá trị tại $(3, 3)$. (b) Cho một mở rộng thứ hai có bậc không quá $2$ theo mỗi biến, và tính giá trị của nó tại $(3, 3)$.
:::

::: exercise exr:barr-bpp {level=2}
Tìm một tập $A$ với $\mathrm{P}^A = \mathrm{BPP}^A \neq \mathrm{NP}^A$ qua hai bước. (a) Chỉ ra rằng $\mathrm{BPP}^A \subseteq \mathrm{P}^A$ với xác suất $1$ đối với một lời sấm ngẫu nhiên $A$: lấy các đồng xu của máy từ các câu trả lời của $A$ cho những từ quá dài để máy hỏi được. (b) Kết hợp (a) với @thm:barr-random-oracle.
:::

::: exercise exr:barr-np-pspace {level=2}
Cho $A = \mathrm{TQBF}$. (a) Chỉ ra $\mathrm{NP}^A = \mathrm{PSPACE}^A$, với mọi bước. (b) Chỉ ra $\mathrm{NP}^A = \mathrm{coNP}^A$ và $\Sigma_k^{p, A} = \mathrm{P}^A$ với mọi $k$. (c) Ở đâu (a) dùng việc các ô của băng câu hỏi được tính vào không gian?
:::

::: exercise exr:barr-zero-one {level=2}
Không dùng @thm:barr-random-oracle, hãy chỉ ra rằng biến cố $\mathrm{P}^A = \mathrm{NP}^A$ có xác suất $0$ hoặc $1$ đối với một lời sấm ngẫu nhiên $A$. (Gợi ý: thay đổi $A$ tại hữu hạn từ, và dùng @thm:indep-kolmogorov-01.) Lập luận này có dùng được cho $\mathrm{NP}^A = \mathrm{coNP}^A$ không?
:::

::: exercise exr:barr-mcsp-np {level=2}
(a) Viết ra chứng minh rằng $\mathrm{MCSP} \in \mathrm{NP}$: mã của một mạch, độ dài của chứng chỉ, và thời gian kiểm tra. (b) Trong một bài toán thứ hai, đầu vào là một mạch $C$ có $n$ đầu vào và một số $s$. Câu hỏi là liệu có mạch nào với không quá $s$ cổng tính cùng một hàm như $C$ hay không. Chỉ ra rằng bài toán này thuộc $\Sigma_2^p$.
:::

::: exercise exr:barr-not-useful {level=2}
Chỉ ra rằng mỗi tính chất sau là kiến thiết và lớn, và tìm một hàm có mạch nhỏ có tính chất đó. (a) $f(0^n) = 0$. (b) $f$ có giá trị $1$ trên một số lẻ từ. Tính chất (b) có hữu ích đối với các tuyển của các hội không, nếu cỡ là số các hội?
:::

::: exercise exr:barr-not-large {level=2}
(a) Cho $\mathcal{P}_n$ chứa hàm chẵn lẻ của $n$ biến và phủ định của nó. Chỉ ra rằng $\mathcal{P}$ là kiến thiết và hữu ích đối với các mạch có mỗi độ sâu hằng $d$, và rằng nó không lớn. (b) Cố định $d \geq 2$ và $S$, và giả sử hàm chẵn lẻ của $n$ biến không có mạch nào có độ sâu $d + 3$ với không quá $2S + 5$ cổng. Chỉ ra rằng ít nhất một nửa số hàm của $n$ biến không có mạch nào có độ sâu $d$ với không quá $S$ cổng. Vì sao điều này không cho một chứng minh tự nhiên?
:::

::: exercise exr:barr-unique {level=2}
(a) Chứng minh bằng quy nạp theo $n$ rằng một đa thức đa tuyến tính trên một trường mà bằng $0$ tại mọi từ của $\{0, 1\}^n$ là đa thức không. (b) Cho $p$ là một số nguyên tố. Có bao nhiêu đa thức trên $\mathbb{F}_p$ theo $n$ biến, có bậc không quá $2$ theo mỗi biến, mở rộng một hàm cho trước trên $\{0, 1\}^n$?
:::

::: exercise exr:barr-up {level=2}
Một tập thuộc $\mathrm{UP}^A$ nếu một máy không tất định với lời sấm $A$ quyết định nó trong thời gian đa thức và có không quá một nhánh chấp nhận trên mỗi đầu vào. (a) Chỉ ra $\mathrm{P}^B \neq \mathrm{UP}^B$ với tập $B$ của @thm:phie-baker-gill-solovay. (b) Máy cho $L_A$ trong @sec:barr-random-oracle đoán một chứng cứ. Tính xác suất để nó có không quá một nhánh chấp nhận trên $1^{10}$ đối với một lời sấm ngẫu nhiên. (c) Chỉ ra rằng nó có không quá một nhánh chấp nhận trên mọi đầu vào với xác suất $0$.
:::

::: exercise exr:barr-fix-polynomial {level=2}
Cho $K$ là một trường có ít nhất $3$ phần tử, và cho $V$ là không gian các đa thức trên $K$ theo $n$ biến có bậc không quá $2$ theo mỗi biến. (a) Chỉ ra rằng các giá trị tại $3^n$ điểm của $\{0, 1, c\}^n$, với một $c \in K \setminus \{0, 1\}$, xác định mỗi đa thức của $V$. (b) Chỉ ra rằng không tập nào có ít hơn $3^n$ điểm làm được điều đó. (c) Một máy biết rằng đa thức mở rộng một hàm đã biết trên các từ. Cần thêm bao nhiêu điểm để xác định nó, và vì sao số này cũng là cần thiết?
:::

::: exercise exr:barr-parity-natural {level=3}
Hãy coi như đã biết hệ quả sau của phương pháp Håstad. Với mọi $d$ và $k$ có $\delta > 0$ và $n_0$ với tính chất sau. Cho $n \geq n_0$, và lấy một mạch có độ sâu $d$ với không quá $n^k$ cổng và $n$ đầu vào. Khi đó có thể cố định giá trị của một số đầu vào sao cho mạch trở thành hằng và ít nhất $n^\delta$ đầu vào vẫn tự do. Đặt $r(n) = \lceil 2 \log_2 n \rceil + 1$, và cho $\mathcal{R}_n$ chứa các hàm không là hằng trên khối lập phương con nào có chiều $r(n)$. Chỉ ra rằng $\mathcal{R}$ là tự nhiên và hữu ích đối với các mạch có mỗi độ sâu hằng và cỡ đa thức, và rằng hàm chẵn lẻ có tính chất này.
:::

::: exercise exr:barr-factoring {level=3}
Hãy coi như đã biết sự kiện sau, kết hợp các bộ sinh của C9 với cách xây dựng của Goldreich, Goldwasser và Micali. Giả sử với một $\delta > 0$ nào đó và mọi $n$ đủ lớn, không mạch nào có cỡ $2^{n^\delta}$ tìm được hai thừa số của ít nhất một phần $2^{-n^\delta}$ các tích của hai số nguyên tố, mỗi số có $\lceil n/2 \rceil$ bit. Khi đó với một $\varepsilon > 0$ nào đó có một họ trong $\mathrm{P/poly}$ giả ngẫu nhiên đối với các mạch có cỡ $2^{k^\varepsilon}$. (a) Chỉ ra rằng @cor:barr-mcsp vẫn đúng khi thay $\mathrm{P}$ bằng $\mathrm{BPP}$. (b) Kết luận: nếu $\mathrm{MCSP} \in \mathrm{BPP}$, thì với mỗi $\delta > 0$ có vô hạn $n$ với một mạch có cỡ $2^{n^\delta}$ phân tích được một phần $2^{-n^\delta}$ các tích này.
:::

::: exercise exr:barr-np-conp-oracle {level=3}
Xây dựng một tập $A$ với $\mathrm{P}^A \neq \mathrm{NP}^A \cap \mathrm{coNP}^A$. (Gợi ý: cho $A$ có đúng một từ với mỗi độ dài $n \geq 1$, và cho $L_A$ chứa $1^n$ nếu từ này bắt đầu bằng $1$. Chọn từ ở một số độ dài như trong @thm:phie-baker-gill-solovay.)
:::

::: exercise exr:barr-size-random {level=2 compute=true}
(a) Dùng `Size` từ `examples/D14/barriers/size.go` trên cả $256$ bảng của ba biến, và kiểm tra các số $5, 33, 114, 80, 24$ của @sec:ckts-opening. (b) Cỡ trung bình của một hàm ngẫu nhiên của ba biến là bao nhiêu? (c) Với xác suất bao nhiêu thì một hàm ngẫu nhiên cần ít nhất bằng số cổng của $x_1 \oplus x_2 \oplus x_3$?
:::

::: exercise exr:barr-lean {level=2 lean=true}
Chứng minh trong Lean rằng đa thức đa tuyến tính của @eq:barr-multilinear trùng với hàm tại mỗi từ. Một từ là một ánh xạ `v : Fin n → Bool`, và chữ cái `v i` là phần tử $1$ hoặc $0$ của vành.

```lean
import Mathlib

open Finset

theorem extension_agrees {R : Type*} [CommRing R] {n : ℕ} (f : (Fin n → Bool) → R)
    (v : Fin n → Bool) :
    (∑ w, f w * ∏ i, (if w i then (if v i then (1 : R) else 0)
      else 1 - (if v i then (1 : R) else 0))) = f v := by
  sorry
```
:::
