---
title: Một ma trận có trị riêng dịch chuyển xa
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/01-ept-opening.md
source_hash: "18a21d83"
translator: agent
reviewed_by: ""
---

Cho $J$ là khối Jordan cấp 16 với trị riêng 0, và cho $E$ có một phần tử duy nhất $10^{-16}$ ở góc $(16, 1)$, cỡ khoảng một đơn vị làm tròn ($u = 2^{-53} \approx 1.1 \cdot 10^{-16}$). Khai triển theo cột thứ nhất,
$$ \det(z I - J - E) = z^{16} - 10^{-16} . $$ {#eq:ept-corner}
Các nghiệm của nó là 16 điểm $0.1 \, e^{2 \pi i k / 16}$ của @fig:ept-opening. Một thay đổi cỡ $10^{-16}$ đã dời trị riêng đi $0.1$.

C1 đã chứng minh rằng mọi trị riêng $\mu$ của $J_n(\lambda) + E$ thỏa mãn $\lvert \mu - \lambda \rvert \le (n \lVert E \rVert_2)^{1/n}$ khi $\lVert E \rVert_2 \le 1/n$ (@prop:evc-jordan-perturbation). Ở đây chặn là $(1.6 \cdot 10^{-15})^{1/16} = 0.119$. Một trị riêng có một khối Jordan cỡ $n$ dịch chuyển như căn bậc $n$ của nhiễu, nên số điều kiện của nó là vô hạn.

## Cùng thay đổi đó trên một ma trận đối xứng

Cho $T$ là ma trận ba đường chéo đối xứng cấp 16 với 2 trên đường chéo và $-1$ ở hai bên, và thêm cùng phần tử ở góc. Theo định lý Bauer-Fike (@prop:man-bauer-fike), các trị riêng dịch chuyển nhiều nhất $10^{-16}$. Các trị riêng tính được của $T + E$ và của $T$ khớp nhau tới $10^{-14}$, mức của sai số làm tròn.

Sự khác biệt nằm ở các vectơ riêng: $T$ có một cơ sở trực chuẩn gồm các vectơ riêng, còn $J$ chỉ có một vectơ riêng, sai khác một hệ số tỉ lệ.

## Một trị riêng tính được có nghĩa là gì

Thuật toán QR của C1 tính các trị riêng đúng của một $A + E$ nào đó với $\lVert E \rVert_2$ là một bội vừa phải của $u \lVert A \rVert_2$. Vậy câu hỏi là: với những $z$ nào thì có một $E$ cỡ như vậy sao cho $z$ là một trị riêng của $A + E$?

Với khối Jordan, câu trả lời là đĩa bán kính khoảng 0.1. Tại $z = 0.1$, giá trị kỳ dị nhỏ nhất của $z I - J$ là $0.99 \cdot 10^{-16}$. Mọi điểm của đĩa đều là một câu trả lời tốt ngang với 0, vì dữ liệu không xác định trị riêng chính xác hơn thế.

@sec:ept-left-right và @sec:ept-normality đo độ nhạy của các trị riêng, @sec:ept-hermitian và @sec:ept-subspaces xét các ma trận Hermite, @sec:ept-pseudospectra vẽ các đĩa như đĩa này, và @sec:ept-field chuyển sang $\lVert A^k \rVert$ và $\lVert e^{tA} \rVert$.

::: check chk:ept-opening
1. Tìm các trị riêng của $J_n + \varepsilon e_n e_1^{\mathsf T}$ với $n = 8$ và $\varepsilon = 10^{-16}$. Môđun của chúng bằng bao nhiêu?
2. Vì sao định lý Bauer-Fike cho chặn $\lVert E \rVert_2$ với ma trận $T$?
3. Một chương trình trả về trị riêng $0.05$ cho một ma trận cách $J_{16}$ trong phạm vi $10^{-16}$. Bạn có thể nói rằng chương trình sai không?
:::
