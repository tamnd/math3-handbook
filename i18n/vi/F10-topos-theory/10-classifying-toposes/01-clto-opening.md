---
title: "Topos phân loại vật"
source: content/F10-topos-theory/10-classifying-toposes/01-clto-opening.md
source_hash: "4a677ee9"
translator: agent
reviewed_by: ""
---

Một tập là một mô hình của lý thuyết có một loại, không có ký hiệu nào và không có tiên đề nào. Một mô hình của lý thuyết này trong một topos $\mathcal{E}$ là một vật của $\mathcal{E}$. Mục này tìm một topos mà các cấu xạ hình học từ $\mathcal{E}$ vào nó là các vật của $\mathcal{E}$, với mọi topos Grothendieck $\mathcal{E}$. Công cụ là các hàm tử phẳng của Chương 7.

## Các hàm tử trên các tập hữu hạn

Cho $\mathsf{FinSet}$ là phạm trù con đầy của $\mathsf{Set}$ trên các tập $[n] = \{1, \dots, n\}$ với $n \ge 0$, trong đó $[0] = \varnothing$. Phạm trù này nhỏ, và mỗi tập hữu hạn đẳng cấu với đúng một vật của nó. Một hàm tử $\mathsf{FinSet} \to \mathsf{Set}$ là một tiền bó trên $\mathcal{C} = \mathsf{FinSet}^{\mathrm{op}}$, nên các hàm tử này tạo thành topos $\mathsf{PSh}(\mathcal{C}) = [\mathsf{FinSet}, \mathsf{Set}]$.

$\mathsf{FinSet}$ có các đối giới hạn hữu hạn. Tổng của $[m]$ và $[n]$ là $[m + n]$, và tập rỗng là vật đầu. Bộ đối cân bằng của $u, v \colon [m] \to [n]$ là tập các lớp của quan hệ tương đương sinh bởi $u(k) \sim v(k)$, được đánh số lại. Đó là các đối giới hạn trong $\mathsf{Set}$. Vậy $\mathcal{C}$ có các giới hạn hữu hạn. Trong $\mathcal{C}$, vật $[n]$ là tích của $n$ bản sao của $[1]$, với các phép chiếu $k \colon [1] \to [n]$ cho $k \in [n]$, và $[0]$ là vật cuối.

Phép nhúng Yoneda gửi $[1]$ đến tiền bó $\mathcal{C}(-, [1]) = \mathsf{FinSet}([1], -)$, và tiền bó này đẳng cấu với phép bao hàm $U \colon \mathsf{FinSet} \to \mathsf{Set}$, $[n] \mapsto [n]$. Ta gọi $U$ là *vật generic*.

::: theorem thm:clto-object-classifier (Topos phân loại vật) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos Grothendieck. Hàm tử
$$ \mathsf{Geom}(\mathcal{E}, [\mathsf{FinSet}, \mathsf{Set}]) \to \mathcal{E} , \qquad f \mapsto f^\ast U , \quad \alpha \mapsto \alpha_U , $$
là một tương đương phạm trù. Nó gửi các phép biến đổi giữa các cấu xạ hình học đến mọi mũi tên của $\mathcal{E}$, không chỉ đến các đẳng cấu. Với một cấu xạ hình học $g \colon \mathcal{F} \to \mathcal{E}$, vật $(f g)^\ast U$ đẳng cấu với $g^\ast (f^\ast U)$, tự nhiên theo $f$.
:::

Topos $[\mathsf{FinSet}, \mathsf{Set}]$ là **topos phân loại vật**.

::: proof
*Kế hoạch.* Định lý Diaconescu đưa các cấu xạ hình học về các hàm tử trên $\mathcal{C}$ bảo toàn các giới hạn hữu hạn. Một hàm tử như vậy được xác định bởi giá trị của nó tại $[1]$.

Theo @thm:gmor-diaconescu, $f \mapsto f^\ast \mathsf{y}$ là một tương đương giữa $\mathsf{Geom}(\mathcal{E}, \mathsf{PSh}(\mathcal{C}))$ và $\mathsf{Flat}(\mathcal{C}, \mathcal{E})$. Vì $\mathcal{C}$ có các giới hạn hữu hạn, @thm:gmor-lex-extension nói rằng các hàm tử phẳng là các hàm tử bảo toàn các giới hạn hữu hạn. Vì $f^\ast \mathsf{y}([1]) \cong f^\ast U$, ta chỉ còn phải chứng minh rằng $A \mapsto A([1])$ là một tương đương từ các hàm tử này đến $\mathcal{E}$.

*Đầy đủ và trung thành.* Cho $A, B \colon \mathcal{C} \to \mathcal{E}$ bảo toàn các giới hạn hữu hạn. Khi đó $B([n])$ là một tích với các phép chiếu $B(k)$, $k \in [n]$. Cho $\alpha \colon A \Rightarrow B$. Tính tự nhiên tại $k$ cho $B(k) \, \alpha_{[n]} = \alpha_{[1]} \, A(k)$, nên $\alpha_{[1]}$ xác định mọi thành phần. Ngược lại, cho $g \colon A([1]) \to B([1])$. Cho $\alpha_{[n]}$ là ánh xạ với $B(k) \, \alpha_{[n]} = g \, A(k)$ cho mỗi $k$. Với một mũi tên $u \colon [m] \to [n]$ của $\mathsf{FinSet}$ và $k \in [m]$, ta được $B(k) B(u) \alpha_{[n]} = B(u k) \alpha_{[n]} = g A(u k) = g A(k) A(u) = B(k) \alpha_{[m]} A(u)$. Vậy $\alpha$ tự nhiên, và $\alpha_{[1]} = g$.

*Mỗi vật là một giá trị.* Cho $X$ là một vật của $\mathcal{E}$, và cho $\gamma^\ast$ là ảnh ngược của cấu xạ hình học vào $\mathsf{Set}$, với $\gamma^\ast [n] = \coprod_{[n]} 1$ (@prop:gmor-to-sets). Đặt $A_X([n]) = X^{\gamma^\ast [n]}$, một vật lũy thừa, và $A_X(u) = X^{\gamma^\ast u}$. Hàm tử $\gamma^\ast$ là một liên hợp trái, nên nó bảo toàn các đối giới hạn hữu hạn của $\mathsf{FinSet}$. Hàm tử $Z \mapsto X^Z$ biến các đối giới hạn thành các giới hạn, vì $\mathcal{E}(Y, X^Z) \cong \mathcal{E}(Z, X^Y)$ tự nhiên theo $Y$ và $Z$. Vậy $A_X$ bảo toàn các giới hạn hữu hạn, và $A_X([1]) = X^1 \cong X$.

*Tính tự nhiên theo $\mathcal{E}$.* Hàm tử $g^\ast$ bảo toàn các giới hạn hữu hạn, nên $g^\ast \circ A$ lại là một hàm tử thuộc loại trên, và $(f g)^\ast \mathsf{y} = g^\ast f^\ast \mathsf{y}$.
:::

Vậy $A_X([n]) \cong X^n$, và ánh xạ $A_X(u) \colon X^n \to X^m$ gửi $(x_1, \dots, x_n)$ đến $(x_{u(1)}, \dots, x_{u(m)})$. Cấu xạ hình học phân loại $X$ có ảnh ngược là $- \otimes_{\mathcal{C}} A_X$.

::: example ex:clto-three (Điểm của một tập ba phần tử)
Phép lấy giá trị tại $[3]$ là một hàm tử $\operatorname{ev}_{[3]} \colon [\mathsf{FinSet}, \mathsf{Set}] \to \mathsf{Set}$. Nó bảo toàn mọi giới hạn và đối giới hạn, vì chúng được tính tại từng giai đoạn. Nó có một liên hợp phải theo @thm:pshf-change-of-base, áp dụng cho hàm tử $1 \to \mathcal{C}$ chọn $[3]$. Vậy $\operatorname{ev}_{[3]}$ là ảnh ngược của một điểm $p$. Vật mà $p$ phân loại là $p^\ast U = U([3]) = [3]$, một tập có ba phần tử. Hàm tử phẳng của $p$ là $[n] \mapsto \mathsf{y}([n])([3]) = \mathsf{FinSet}([n], [3])$, có $3^n$ phần tử, như @thm:clto-object-classifier dự đoán. @fig:clto-opening vẽ hàm tử này.
:::

## Vì sao định lý là một khuôn mẫu

Chứng minh đã dùng ba sự kiện. Phạm trù $\mathcal{C}$ có các giới hạn hữu hạn. Vật $[1]$ sinh ra $\mathcal{C}$ qua các giới hạn hữu hạn. Một hàm tử bảo toàn các giới hạn hữu hạn được xác định bởi giá trị của nó tại $[1]$. Với một nhóm, cùng khuôn mẫu đó dùng được với các nhóm có trình bày hữu hạn thay cho các tập hữu hạn (Mục 10.7). Với một vành địa phương, các hàm tử còn phải gửi một số phủ đến các họ toàn cấu đồng thời, và một tôpô xuất hiện. Để xét mọi lý thuyết cùng một lúc, ta dựng phạm trù $\mathcal{C}$ từ các công thức của lý thuyết.

::: check chk:clto-opening
1. Tìm hàm tử phẳng $\mathcal{C} \to \mathsf{Set}$ của điểm phân loại tập rỗng. Ảnh ngược của điểm đó gửi hàm tử $\mathsf{FinSet} \to \mathsf{Set}$ nào đến $\varnothing$?
2. Cho $X$ là một vật của $\mathcal{E}$. Chỉ ra rằng cấu xạ hình học phân loại $X \times X$ phân tích được thành cấu xạ hình học phân loại $X$ rồi đến một cấu xạ hình học $[\mathsf{FinSet}, \mathsf{Set}] \to [\mathsf{FinSet}, \mathsf{Set}]$. Mô tả tác dụng của ảnh ngược của cấu xạ thứ hai lên $U$.
:::
