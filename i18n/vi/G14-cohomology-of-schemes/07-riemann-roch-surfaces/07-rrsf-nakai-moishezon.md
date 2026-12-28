---
title: "Những ước nào là dồi dào"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/07-rrsf-nakai-moishezon.md
source_hash: "79179f4c"
translator: agent
reviewed_by: ""
---

## Tiêu chuẩn

Một ước dồi dào $H$ có $H^2 > 0$ và $H \cdot C > 0$ với mỗi đường cong $C$ (@cor:rrsf-positive). Các số này quyết định tính dồi dào. Để chứng minh, ta cần một bổ đề về các cấu xạ hữu hạn.

::: lemma lem:rrsf-finite-fibres (Các thớ hữu hạn) {lean="none: Mathlib không có tính mạch lạc của các ảnh trực tiếp"}
Cho $X$ là một lược đồ xạ ảnh trên $k$, $Y$ là một lược đồ tách thuộc loại hữu hạn trên $k$ và $\varphi : X \to Y$ là một $k$-cấu xạ. Nếu thớ trên mỗi điểm đóng của $Y$ là một tập hữu hạn thì $\varphi$ là hữu hạn.
:::

::: proof
Chứng minh của @lem:rrcv-finite dùng các giả thiết sau: $X$ là xạ ảnh, $Y$ là tách và thuộc loại hữu hạn, và mỗi thớ trên một điểm đóng là một tập hữu hạn các điểm đóng. Ta nhắc lại các bước của nó. Cấu xạ này là riêng, nên $\varphi_\ast\mathcal{O}_X$ là mạch lạc, và chỉ cần chứng minh rằng $\varphi$ là afin. Cho $y$ là một điểm đóng và $S = \varphi^{-1}(y)$. Theo @thm:sfin-serre, một dạng nào đó trên không gian xạ ảnh của $X$ không có không điểm nào trên $S$, nên $S$ nằm trong một tập mở afin $U \subseteq X$. Tập $\varphi(X \setminus U)$ là đóng và không chứa $y$. Cho $V$ là một lân cận mở afin của $y$ không gặp tập này. Khi đó $\varphi^{-1}(V) = U \times_Y V$ là đóng trong $U \times_k V$, nên nó là afin. Các tập $V$ phủ $Y$.
:::

Phát biểu tiếp theo là **tiêu chuẩn Nakai-Moishezon** cho các mặt.

::: theorem thm:rrsf-nakai-moishezon (Nakai và Moishezon) {lean="none: Mathlib không có phép ghép cặp giao trên một mặt"}
Một bó khả nghịch $\mathcal{L}$ trên một mặt $X$ là dồi dào khi và chỉ khi $\mathcal{L}^2 > 0$ và $\mathcal{L} \cdot \mathcal{O}_X(C) > 0$ với mỗi đường cong $C$ trên $X$. Ở đây $\mathcal{L}^2$ là số $\mathcal{L} \cdot \mathcal{L}$.
:::

::: proof
Chỉ còn một chiều cần chứng minh. Giả sử các số này là dương.

*Một ước.* Cho $H$ là một ước dồi dào, và chọn $H$ hữu hiệu và khác $0$. Nó là một tổng các đường cong, nên $\mathcal{L} \cdot \mathcal{O}_X(H) > 0$. Theo @cor:rrsf-effective, một lũy thừa $\mathcal{L}^m$ nào đó với $m \geq 1$ là $\mathcal{O}_X(D)$ với một ước hữu hiệu $D \neq 0$. Theo @lem:lbd-ample-rules, ta có thể thay $\mathcal{L}$ bằng $\mathcal{L}^m$, nên giả sử $\mathcal{L} = \mathcal{O}_X(D)$.

*Trên ước đó.* Bậc của $\mathcal{L}$ trên mỗi thành phần $C$ của $D$ là $\mathcal{L} \cdot \mathcal{O}_X(C) > 0$. Theo @prop:rrcv-ample, $\mathcal{L}|_D$ là dồi dào, kể cả khi $D$ khả quy hoặc không rút gọn.

*Các lát cắt nâng lên được.* Với $n \geq 1$, ta có dãy khớp
$$ 0 \to \mathcal{L}^{n-1} \to \mathcal{L}^n \to \mathcal{L}^n|_D \to 0 . $$ {#eq:rrsf-restrict}
Theo @thm:sfin-ample, $H^1(D, \mathcal{L}^n|_D) = 0$ với mọi $n$ đủ lớn. Vậy $H^1(\mathcal{L}^{n-1}) \to H^1(\mathcal{L}^n)$ là toàn ánh với $n$ đủ lớn, và các số $h^1(\mathcal{L}^n)$ không tăng. Kể từ một $n$ nào đó, chúng không đổi, và khi đó các toàn ánh này là song ánh. Vậy $H^0(X, \mathcal{L}^n) \to H^0(D, \mathcal{L}^n|_D)$ là toàn ánh với mọi $n$ đủ lớn.

*Các lát cắt sinh ra bó.* Chọn $n$ cũng đủ lớn để $\mathcal{L}^n|_D$ được sinh bởi các lát cắt toàn cục. Tại một điểm của $D$, một lát cắt nào đó của $\mathcal{L}^n|_D$ khác không, và nó nâng lên thành một lát cắt của $\mathcal{L}^n$. Tại một điểm bên ngoài $D$, lát cắt có ước là $nD$ không triệt tiêu. Vậy $\mathcal{L}^n$ được sinh bởi các lát cắt toàn cục.

*Một cấu xạ hữu hạn.* Theo @thm:lbd-maps, có một $k$-cấu xạ $\varphi : X \to \mathbb{P}^N_k$ với $\varphi^\ast\mathcal{O}(1) \cong \mathcal{L}^n$. Nếu thớ trên một điểm đóng là vô hạn thì nó chứa một đường cong $C$. Khi đó thu hẹp của $\mathcal{L}^n$ lên $C$ là một kéo lùi từ một điểm, do đó có bậc $0$. Nhưng bậc này là $n\,\mathcal{L} \cdot \mathcal{O}_X(C) > 0$. Vậy $\varphi$ là hữu hạn theo bổ đề, và $\mathcal{L}^n$ là dồi dào theo @prop:sfin-ample-finite. Khi đó $\mathcal{L}$ là dồi dào.
:::

::: corollary cor:rrsf-ample-numerical (Tính dồi dào là một tính chất về số) {lean="none: Mathlib không có phép ghép cặp giao trên một mặt"}
Giả sử $D \equiv D'$. Nếu $D$ là dồi dào thì $D'$ là dồi dào.
:::

::: proof
Các số $D^2$ và $D \cdot C$ trong @thm:rrsf-nakai-moishezon chỉ phụ thuộc vào lớp của $D$ trong $\operatorname{Num} X$.
:::

Vậy các lớp dồi dào là một tập con của $\operatorname{Num} X$. Theo tiêu chuẩn này, một tổng các ước dồi dào là dồi dào: $(D + D') \cdot C > 0$, và $D \cdot D' > 0$ vì một bội của $D'$ là hữu hiệu. Trong $\operatorname{Num} X \otimes \mathbb{R}$, chúng sinh ra *nón dồi dào*.

## Hai nón dồi dào

Tiêu chuẩn cho ta các nón dồi dào của hai mặt, được vẽ trong @fig:rrsf-ample.

::: example ex:rrsf-ample-cones (Mặt bậc hai và mặt phẳng được nổ tại một điểm)

1. Trên mặt bậc hai, cho $C$ là một đường cong kiểu $(c, d)$. Một thớ $F$ nào đó và một thớ $G$ nào đó không chứa $C$, nên $d = C \cdot F \geq 0$ và $c = C \cdot G \geq 0$. Hai số này không cùng bằng $0$, vì $\mathcal{O}(1, 1)$ là dồi dào. Vậy $\mathcal{O}(a, b)$ là dồi dào khi và chỉ khi $a, b > 0$. Các điều kiện này là cần vì $b = \mathcal{O}(a, b) \cdot F$ và $a = \mathcal{O}(a, b) \cdot G$. Nếu chúng được thỏa mãn thì $2ab > 0$ và $ad + bc > 0$.
2. Trên $X_1$, mặt phẳng được nổ tại điểm $P$, đặt $F = L - E$. Các biến đổi ngặt của các đường thẳng đi qua $P$ là các đường cong trong lớp này, và qua mỗi điểm của $X_1$ có một đường cong như vậy. Ta có $F^2 = 0$ và $F \cdot E = 1$. Ước $D = aL - bE$ là dồi dào khi và chỉ khi $a > b > 0$. Các điều kiện này là cần, vì $D \cdot E = b$ và $D \cdot F = a - b$. Giả sử chúng được thỏa mãn. Khi đó $D^2 = a^2 - b^2 > 0$. Một đường cong $C \neq E$ trong lớp $cL - dE$ có $d = C \cdot E \geq 0$, và $c - d = C \cdot F \geq 0$ vì một đường cong nào đó của lớp $F$ không chứa $C$. Nếu $c = 0$ thì $d = 0$ và $C \sim 0$, và điều này không thể xảy ra với một đường cong. Vậy $c > 0$, và $D \cdot C = ac - bd \geq (a - b)c > 0$.
:::

::: figure fig:rrsf-ample {fig=g14-rrsf-ample width=0.95}
Các nón dồi dào (tô bóng) của mặt bậc hai và của mặt phẳng được nổ tại một điểm. Các đường nét đứt là nón $D^2 = 0$. Trên mặt bậc hai, nón dồi dào là một nửa của $D^2 > 0$. Trên $X_1$, đường cong $E$ cắt bỏ một phần.
:::

## Cần có điều kiện về bình phương

Trong các ví dụ trên, từ $\mathcal{L} \cdot C > 0$ với mọi đường cong $C$ đã suy ra $\mathcal{L}^2 > 0$. Nói chung thì không phải như vậy.

::: example ex:rrsf-mumford (Ví dụ của Mumford)
Cho $C$ là một đường cong xạ ảnh trơn có giống $g \geq 2$ trên $\mathbb{C}$. Có một bó tự do địa phương $\mathcal{E}$ hạng $2$ và bậc $0$ trên $C$ mà mọi lũy thừa đối xứng của nó đều ổn định. Trên mặt $X = \mathbb{P}(\mathcal{E})$, bó $\mathcal{L} = \mathcal{O}(1)$ có bậc dương trên mỗi đường cong, và nó không dồi dào. Ta phát biểu điều này mà không chứng minh. Đây là Định lý 2.3 cùng với Ví dụ 2.5 của [@liuouyang2020], trong đó ví dụ này được giới thiệu là một ví dụ của Mumford và được trích từ Chương I, Mục 10 của [@hartshorne1970].

Bình phương là $\mathcal{L}^2 = \deg\mathcal{E} = 0$ theo @prop:rrsf-ruled, nên tiêu chuẩn khớp với điều này. Không có bội nào của $\mathcal{L}$ là hữu hiệu: nếu $m\mathcal{L}$ là lớp của một tổng các đường cong thì $m\mathcal{L}^2 > 0$.
:::

::: check chk:rrsf-nakai-moishezon

1. Cho $X$ là một mặt với $\operatorname{Num} X \cong \mathbb{Z}$. Chỉ ra rằng mỗi ước $D$ sao cho có một đường cong $C$ với $D \cdot C > 0$ đều là dồi dào.
2. Trên $X_1$, lấy $\mathcal{L} = \mathcal{O}(L)$. Điều kiện nào của tiêu chuẩn không được thỏa mãn, và cấu xạ của $\mathcal{L}$ làm gì?
3. Chứng minh dùng $\mathcal{L}^2 > 0$ ở chỗ nào?
:::
