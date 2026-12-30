---
title: "Chứng minh"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/05-freu-proof.md
source_hash: "9abad8b9"
translator: agent
reviewed_by: ""
---

Ta giữ nguyên kiểu $n$-liên thông có điểm gốc $(X, x_0)$ với $n \ge 0$, các mã của @lem:freu-codes, lát cắt $e$ và các đường $H_1$ và $\beta_{x_1}$ của @sec:freu-codes. @fig:freu-proof cho thấy các kết quả của những chương trước mà chứng minh dùng đến.

::: figure fig:freu-proof {fig=f11-freu-proof width=0.8}
Các kết quả được dùng trong chứng minh. Chương 6 cho phép treo và các đường nằm trên một đường trong một họ kiểu hàm, Chương 7 cho các phép chặt cụt và các ánh xạ liên thông, còn Chương 4 cho tính đơn trị. Bổ đề liên thông của tổng nêm và các mã kết hợp chúng lại, rồi định lý được suy ra. Các mũi tên chỉ ghi các chỗ dùng chính: các mã và bước cuối cũng dùng các phép chặt cụt.
:::

::: theorem thm:freu-freudenthal (Định lý treo Freudenthal) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so suspensions and connected maps of types have no counterpart there"}
Cho $(X, x_0)$ là một kiểu có điểm gốc trong $\mathcal{U}_i$ và là $n$-liên thông, với $n \ge 0$. Khi đó ánh xạ đơn vị của phép treo $\sigma : X \to \Omega(\Sigma X, \mathrm{N})$ là $2n$-liên thông. Ánh xạ $\mathrm{merid} : X \to (\mathrm{N} = \mathrm{S})$ cũng là $2n$-liên thông. Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$, và tính ngoại diên của hàm cho hai vũ trụ này.
:::

Chứng minh gồm bốn bước.

1. Cho mỗi kiểu $\mathrm{Code}_{\mathrm{S}}(q)$ một phần tử $c(q)$, bằng phép vận chuyển trong $\mathrm{Code}$.
2. Tính $c(m_{x_1})$, bằng tính đơn trị và đường $H_1$.
3. Chỉ ra rằng mỗi phần tử của $\mathrm{Code}_{\mathrm{S}}(q)$ đều bằng $c(q)$, bằng quy nạp trên phép chặt cụt và quy nạp đường.
4. Chuyển kết quả sang $\mathrm{Code}_{\mathrm{N}}(u)$ bằng tương đương $E_{x_0, u}$.

::: proof
Bước 1: tâm. Đặt $c_0 := \lvert (x_0, \sigma_0) \rvert : \mathrm{Code}_{\mathrm{N}}(\mathrm{refl})$. Cho $q : \mathrm{N} = \mathrm{S}$. Theo @lem:freu-codes, $\mathrm{apd}_{\mathrm{Code}}(q)$ là một đường nằm trên $q$ từ $\mathrm{Code}_{\mathrm{N}}$ tới $\mathrm{Code}_{\mathrm{S}}$. Vậy $L_q(\mathrm{apd}_{\mathrm{Code}}(q))(\mathrm{refl})$ là một đường $\mathrm{Code}_{\mathrm{N}}(\mathrm{refl}) = \mathrm{Code}_{\mathrm{S}}(\mathrm{refl} \bullet q)$. Định nghĩa
$$ c(q) := \mathrm{transport}^{\mathrm{Code}_{\mathrm{S}}}\Big(\mathrm{lu}_q,\ \mathrm{transport}^{Z \mapsto Z}\big(L_q(\mathrm{apd}_{\mathrm{Code}}(q))(\mathrm{refl}),\ c_0\big)\Big) . $$
Đây là một định nghĩa bằng hai phép vận chuyển cho mọi $q$, không có quy nạp trên $q$.

Bước 2: tâm tại một kinh tuyến. Cho $x_1 : X$ và $q \equiv m_{x_1}$. Áp dụng $\mathrm{happly}$ tại $\mathrm{refl}$ cho đường của @lem:freu-codes, rồi áp dụng phần 1 của @lem:uafe-transport-ua. Ta được
$$ \mathrm{transport}^{Z \mapsto Z}\big(L_{m_{x_1}}(\mathrm{apd}_{\mathrm{Code}}(m_{x_1}))(\mathrm{refl}),\ c_0\big) = E_{x_1, \mathrm{refl}}(c_0) . $$
Ta tính vế phải qua bốn bước.

1. Theo @lem:freu-codes, $E_{x_1, \mathrm{refl}}(c_0) \equiv \mathrm{transport}^{v \mapsto \mathrm{Code}_{\mathrm{S}}(v \bullet m_{x_1})}(\sigma_0, e(x_1, x_0))$.
2. Đường $H_1(x_1)$ biến hạng thức này thành kết quả vận chuyển $\lvert (x_1, \beta_{x_1}) \rvert$ dọc theo $\sigma_0$.
3. Theo @eq:freu-transport với $h := \mathrm{merid}$ và $k := - \bullet m_{x_1}$, kết quả vận chuyển đó là $\lvert (x_1, \beta_{x_1} \bullet \mathrm{ap}_{- \bullet m_{x_1}}(\sigma_0)) \rvert$.
4. Theo định nghĩa của $\beta_{x_1}$ và các luật grupoit, đường trong đó bằng $\mathrm{lu}_{m_{x_1}}^{-1}$.

Vậy phép vận chuyển bên trong của $c(m_{x_1})$ cho kết quả bằng $\lvert (x_1, \mathrm{lu}_{m_{x_1}}^{-1}) \rvert$. Theo @eq:freu-transport với $k := \mathrm{id}$, và phần 4 của @prop:pths-ap-laws, $c(m_{x_1})$ bằng $\lvert (x_1, \mathrm{lu}_{m_{x_1}}^{-1} \bullet \mathrm{lu}_{m_{x_1}}) \rvert$, và do đó bằng $\lvert (x_1, \mathrm{refl}) \rvert$.

Bước 3: phép co rút. Ta chỉ ra rằng $d = c(q)$ với mọi $q : \mathrm{N} = \mathrm{S}$ và $d : \mathrm{Code}_{\mathrm{S}}(q)$. Với $q$ cố định, đây là các đường trong một $2n$-kiểu, nên nhờ quy nạp trên phép chặt cụt, ta có thể lấy $d \equiv \lvert (x_1, r) \rvert$ với $r : m_{x_1} = q$. Đầu mút $q$ của $r$ là tự do, nên quy nạp đường có gốc trên $r$ đưa khẳng định về $q \equiv m_{x_1}$ và $r \equiv \mathrm{refl}$. Đây là đường của Bước 2, đọc theo chiều ngược lại. Vậy mỗi $\mathrm{Code}_{\mathrm{S}}(q) \equiv \lVert \mathrm{fib}_{\mathrm{merid}}(q) \rVert_{2n}$ đều co rút được, và $\mathrm{merid}$ là $2n$-liên thông.

Bước 4: các thớ của $\sigma$. Với $u : \mathrm{N} = \mathrm{N}$, tương đương $E_{x_0, u}$ của @lem:freu-codes đi từ $\mathrm{Code}_{\mathrm{N}}(u) \equiv \lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ tới kiểu co rút được $\mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_0})$. Theo phần 2 của @thm:ntyp-closure, $\lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ co rút được. Vậy $\sigma$ là $2n$-liên thông.

Các tiên đề là các tiên đề của @lem:freu-codes, và Bước 2 dùng tính đơn trị cho $\mathcal{U}_i$ trong @lem:uafe-transport-ua.
:::

Họ $\mathrm{Code}$ trên toàn bộ $\Sigma X$ chỉ cần đến trong Bước 1. Một đường $q : \mathrm{N} = \mathrm{S}$ không nhất thiết là một kinh tuyến, nên tâm tại $q$ phải có được từ phép vận chuyển dọc theo chính $q$. Bước 3 chỉ cần các giá trị $c(m_{x_1})$: khi đã cho một phần tử $\lvert (x_1, r) \rvert$, quy nạp đường chuyển $q$ về một kinh tuyến.

Chứng minh cần giả thiết $n \ge 0$ trong Bước 3 của chứng minh của @lem:freu-codes. Phát biểu của @thm:freu-wedge-connectivity cũng đòi hỏi giả thiết này, nhưng chứng minh của nó vẫn đúng với $n = -1$. Với $n = -1$, khẳng định sẽ nói rằng $\sigma$ là $(-2)$-liên thông, điều này đúng với mọi ánh xạ.

::: check chk:freu-proof

1. Vì sao Bước 1 dùng phép vận chuyển dọc theo $q$ mà không dùng quy nạp đường trên $q$?
2. Trong Bước 3, vì sao ta có thể lấy $d \equiv \lvert (x_1, r) \rvert$?
3. Bước 2 dùng phần nào của lát cắt $e$?
:::
