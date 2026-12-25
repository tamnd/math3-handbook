---
title: Phép bện và tính đối xứng
source: content/F6-category-theory/10-monoidal-closed/04-mcc-braided.md
source_hash: "946651fc"
translator: agent
reviewed_by: ""
---

Mục này thêm vào một phạm trù monoidal một đẳng cấu tự nhiên $A \otimes B \to B \otimes A$. Đẳng cấu này phải thỏa hai lục giác. Các không gian vectơ phân bậc có một phép bện thứ hai, và các nhóm bện cho các phép bện có bình phương không phải là cấu xạ đồng nhất.

## Định nghĩa

::: definition def:mcc-braided (Phạm trù monoidal bện và phạm trù monoidal đối xứng)
Một **phạm trù monoidal bện** là một phạm trù monoidal $\mathcal{C}$ cùng với một đẳng cấu tự nhiên $\sigma_{A, B} \colon A \otimes B \to B \otimes A$, gọi là **phép bện**, sao cho với mọi vật $A$, $B$ và $C$, hai lục giác sau giao hoán:
$$ \alpha_{B, C, A} \circ \sigma_{A, B \otimes C} \circ \alpha_{A, B, C} = (1_B \otimes \sigma_{A, C}) \circ \alpha_{B, A, C} \circ (\sigma_{A, B} \otimes 1_C) , $$ {#eq:mcc-hexagon}
$$ \alpha^{-1}_{C, A, B} \circ \sigma_{A \otimes B, C} \circ \alpha^{-1}_{A, B, C} = (\sigma_{A, C} \otimes 1_B) \circ \alpha^{-1}_{A, C, B} \circ (1_A \otimes \sigma_{B, C}) . $$
Nó là một **phạm trù monoidal đối xứng** khi thêm vào đó $\sigma_{B, A} \circ \sigma_{A, B} = 1_{A \otimes B}$ với mọi $A$ và $B$.
:::

::: lean def:mcc-braided
:::

Lục giác thứ nhất so sánh hai cách dời $A$ sang phải: vượt qua $B \otimes C$ trong một bước, hoặc vượt qua $B$ rồi vượt qua $C$ (@fig:mcc-hexagon). Lục giác thứ hai làm điều tương tự cho $C$ dời sang trái. Trong một phạm trù monoidal đối xứng, lục giác thứ hai suy ra từ lục giác thứ nhất, vì $\sigma_{A, B}$ là nghịch đảo của $\sigma_{B, A}$. Nếu ta bỏ qua các phép kết hợp, như định lý nhất quán cho phép, các lục giác có dạng
$$ \sigma_{A, B \otimes C} = (1_B \otimes \sigma_{A, C}) \circ (\sigma_{A, B} \otimes 1_C) , \qquad \sigma_{A \otimes B, C} = (\sigma_{A, C} \otimes 1_B) \circ (1_A \otimes \sigma_{B, C}) . $$

Sau đây là bốn ví dụ.

1. *Tích.* Trong một phạm trù có các tích hữu hạn, phép đổi chỗ $\sigma = \langle \pi_2, \pi_1 \rangle \colon A \times B \to B \times A$ là một phép đối xứng. Cả hai vế của @eq:mcc-hexagon là các cấu xạ $(A \times B) \times C \to B \times (C \times A)$ có các thành phần là các phép chiếu lên $B$, $C$ và $A$, nên chúng bằng nhau, và $\sigma \circ \sigma$ có các thành phần của cấu xạ đồng nhất. Vậy $\mathsf{Set}$, $\mathsf{Top}$ và $\mathsf{Cat}$ là monoidal đối xứng.
2. *Không gian vectơ.* Trong $(\mathsf{Vect}_K, \otimes, K)$, phép đổi chỗ $v \otimes w \mapsto w \otimes v$ là một phép đối xứng, bằng cách kiểm tra trên các tensor thuần.
3. *Một vị nhóm giao hoán.* Trong phạm trù monoidal rời rạc của một vị nhóm $M$, một phép bện là một cấu xạ đồng nhất $1_{m n} \colon m n \to n m$. Vậy nó tồn tại khi và chỉ khi $M$ giao hoán, và khi đó nó là một phép đối xứng.
4. *Không gian vectơ phân bậc.* Quy tắc dấu của @prop:mcc-graded-symmetric dưới đây cho một phép đối xứng không phải là phép đổi chỗ.

Các tự hàm tử của $\mathsf{Set}$ không có phép bện, vì $F \circ G$ và $G \circ F$ không nhất thiết đẳng cấu (@sec:mcc-opening).

::: figure fig:mcc-hexagon {fig=f6-mcc-hexagon width=0.95}
Lục giác thứ nhất của một phép bện, và các dấu của quy tắc dấu trên các không gian vectơ phân bậc. Bên trái: hai đường đi từ $(A \otimes B) \otimes C$ tới $B \otimes (C \otimes A)$, với $A B$ viết thay cho $A \otimes B$, là bằng nhau. Đường trên dời $A$ vượt qua $B \otimes C$ trong một bước, và đường dưới dời $A$ vượt qua $B$ rồi vượt qua $C$. Bên phải: với các vectơ thuần nhất $a$, $b$ và $c$ có bậc $|a|$, $|b|$ và $|c|$, đường trên nhân $a \otimes b \otimes c$ với $(-1)^{|a| (|b| + |c|)}$ và đường dưới nhân với $(-1)^{|a| |b|} (-1)^{|a| |c|}$. Bảng liệt kê cả hai dấu cho tám cách chọn bậc. Chương trình kiểm tra cả hai lục giác và $\sigma \circ \sigma = 1$ dưới dạng các ma trận hoán vị có dấu, trên mọi bộ ba không gian phân bậc có số chiều tối đa $2$.
:::

## Không gian vectơ phân bậc

Một không gian vectơ phân bậc là một không gian vectơ $V$ cùng với một phân tích $V = V_0 \oplus V_1$. Các vectơ của $V_0$ là chẵn và các vectơ của $V_1$ là lẻ. Một vectơ nằm trong $V_0$ hoặc trong $V_1$ là thuần nhất, và bậc $|v|$ của nó là $0$ hoặc $1$. Một cấu xạ giữa các không gian phân bậc là một ánh xạ tuyến tính $f$ với $f(V_0) \subseteq W_0$ và $f(V_1) \subseteq W_1$. Tích tensor $V \otimes W$ được phân bậc bởi
$$ (V \otimes W)_0 = (V_0 \otimes W_0) \oplus (V_1 \otimes W_1) , \qquad (V \otimes W)_1 = (V_0 \otimes W_1) \oplus (V_1 \otimes W_0) , $$
để $|v \otimes w| = |v| + |w|$ theo modulo $2$. Trường $K$ được phân bậc với $K_1 = 0$. Phép kết hợp và các phép đơn vị của $\mathsf{Vect}_K$ bảo toàn bậc, nên các không gian vectơ phân bậc tạo thành một phạm trù monoidal.

::: proposition prop:mcc-graded-symmetric (Quy tắc dấu) {lean="none: thư viện này chưa phát biểu các đồng nhất thức lục giác"}
Cho $K$ là một trường. Trên các không gian vectơ phân bậc trên $K$, các ánh xạ tuyến tính với
$$ \sigma_{V, W}(v \otimes w) = (-1)^{|v| |w|} \, w \otimes v $$
với $v$ và $w$ thuần nhất tạo thành một phép đối xứng. Nếu đặc số của $K$ khác $2$, phép đối xứng này không phải là phép đổi chỗ.
:::

::: proof
Trên $V_i \otimes W_j$, ánh xạ $\sigma$ bằng $(-1)^{i j}$ nhân với phép đổi chỗ, nên nó tuyến tính, bảo toàn bậc, và là một đẳng cấu. Với các cấu xạ $f$ và $g$, $\sigma((f \otimes g)(v \otimes w)) = (-1)^{|f(v)| |g(w)|} g(w) \otimes f(v)$, và $|f(v)| = |v|$ và $|g(w)| = |w|$ khi các vectơ này khác $0$. Vậy $\sigma$ tự nhiên. Trong @eq:mcc-hexagon, các phép kết hợp gửi tensor thuần tới tensor thuần với cùng các nhân tử. Trên $(a \otimes b) \otimes c$ với các nhân tử thuần nhất, vế trái cho dấu $(-1)^{|a| (|b| + |c|)}$, vì $|b \otimes c| = |b| + |c|$. Vế phải cho $(-1)^{|a| |b|} (-1)^{|a| |c|}$, cùng một dấu. Lục giác thứ hai cho $(-1)^{(|a| + |b|) |c|}$ ở cả hai vế theo cùng cách đó. Cuối cùng $\sigma \circ \sigma$ nhân $v \otimes w$ với $(-1)^{2 |v| |w|} = 1$. Với một vectơ lẻ $v \ne 0$, $\sigma(v \otimes v) = -v \otimes v$, khác $v \otimes v$ khi $2 \ne 0$ trong $K$.
:::

Hàm tử quên từ các không gian phân bậc tới $\mathsf{Vect}_K$ là monoidal mạnh, với các cấu xạ đồng nhất làm $\varphi$ và $\varphi_0$. Nó không gửi quy tắc dấu tới phép đổi chỗ. Phép đổi chỗ cũng là một phép đối xứng của các không gian phân bậc, nên một phạm trù monoidal có hai phép đối xứng khác nhau.

## Phép bện dưới dạng ma trận

Gói `monoidal` lưu một không gian phân bậc bằng danh sách bậc của các vectơ cơ sở của nó. Hàm `Braid` dựng ma trận của $\sigma_{U, V}$: nó gửi $e_i \otimes f_k$, ở vị trí $i n + k$, tới $\pm f_k \otimes e_i$, ở vị trí $k m + i$, với dấu $-1$ khi cả hai vectơ đều lẻ.

```go file=examples/F6/monoidal/monoidal.go region=swap
m, n := u.Dim(), v.Dim()
perm := make([]int, m*n)
sign := make([]int64, m*n)
for i := 0; i < m; i++ {
    for k := 0; k < n; k++ {
        perm[i*n+k] = k*m + i // e_i ⊗ f_k goes to f_k ⊗ e_i
        sign[i*n+k] = 1
        if u[i] == 1 && v[k] == 1 { // two odd vectors pass each other
            sign[i*n+k] = -1
        }
    }
}
```

Vì các phép kết hợp là ma trận đơn vị, hàm `Hexagons` kiểm tra hai dạng rút gọn của các lục giác ở trên bằng @alg:mcc-kronecker, trên mọi bộ ba không gian phân bậc có số chiều tối đa $2$.

## Bện

Một phép bện không nhất thiết là một phép đối xứng. Trên $n$ sợi, nhóm bện $B_n$ có các phần tử sinh $s_1, \dots, s_{n - 1}$, trong đó $s_i$ cho sợi $i$ bắt chéo lên trên sợi $i + 1$, và các quan hệ $s_i s_{i + 1} s_i = s_{i + 1} s_i s_{i + 1}$ và $s_i s_j = s_j s_i$ với $|i - j| \ge 2$. Các bện tạo thành một phạm trù monoidal bện ngặt với các số tự nhiên làm vật, nhóm $B_n$ làm các cấu xạ $n \to n$, và không có cấu xạ nào giữa các số khác nhau. Tích đặt hai bện cạnh nhau, và $\sigma_{1, 1} = s_1$. Ở đây $s_1 \circ s_1$ không phải là cấu xạ đồng nhất, vì $B_2$ là nhóm cyclic vô hạn. Trong một phạm trù monoidal bện bất kỳ, $B_n$ tác động lên $A \otimes \cdots \otimes A$ với $n$ nhân tử, và trong một phạm trù monoidal đối xứng, tác động này phân tích qua nhóm đối xứng $S_n$.

::: check chk:mcc-braided
1. Kiểm tra lục giác thứ nhất trong $(\mathsf{Set}, \times, 1)$ trên phần tử $((a, b), c)$.
2. Trong các không gian phân bậc, cho $u$ chẵn còn $v$ và $w$ lẻ. Tính $\sigma(u \otimes v)$, $\sigma(v \otimes w)$ và $\sigma(v \otimes (u \otimes w))$.
3. Trong $(\mathsf{Set}, \times, 1)$, chứng minh rằng $\sigma_{1, A} = \rho_A^{-1} \circ \lambda_A$.
:::
