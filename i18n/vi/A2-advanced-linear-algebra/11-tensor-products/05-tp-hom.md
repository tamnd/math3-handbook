---
title: Ánh xạ như tensor
source: content/A2-advanced-linear-algebra/11-tensor-products/05-tp-hom.md
source_hash: "9b52c847"
translator: agent
reviewed_by: ""
---

Tích ngoài $w a^{\mathsf T}$ của một cột $w$ và một hàng $a^{\mathsf T}$ là ánh xạ tuyến tính $v \mapsto (a^{\mathsf T} v) w$, và hàng đó là một phiếm hàm tuyến tính. Mục này cho thấy mọi ánh xạ tuyến tính là một tổng các tích như vậy, và đọc vết và phép hợp thành như những phép toán trên tensor.

## Ánh xạ tuyến tính từ tensor

Cho $V$ và $W$ là các không gian vectơ trên $F$, và $V^{*}$ là không gian đối ngẫu của $V$ (@def:dual-space). Với $\alpha \in V^{*}$ và $w \in W$, ánh xạ $v \mapsto \alpha(v) w$ là tuyến tính từ $V$ vào $W$, và ảnh của nó là đường thẳng qua $w$ khi $\alpha \ne 0$ và $w \ne 0$. Nó phụ thuộc song tuyến tính vào cặp $(\alpha, w)$. Theo tính chất phổ dụng, có đúng một ánh xạ tuyến tính
$$ \Phi : V^{*} \otimes W \to \operatorname{Hom}(V, W), \qquad \Phi(\alpha \otimes w)(v) = \alpha(v)\, w. $$ {#eq:tp-hom-map}

::: theorem thm:tp-hom (Ánh xạ tuyến tính là tensor)
Nếu $V$ và $W$ hữu hạn chiều thì ánh xạ $\Phi$ của @eq:tp-hom-map là một đẳng cấu $V^{*} \otimes W \cong \operatorname{Hom}(V, W)$.
:::

::: proof
Cho $e_1, \dots, e_n$ là một cơ sở của $V$ với cơ sở đối ngẫu $\varepsilon_1, \dots, \varepsilon_n$ (@thm:dual-basis), và $f_1, \dots, f_m$ là một cơ sở của $W$. Theo @thm:tp-basis các tensor $\varepsilon_j \otimes f_i$ lập thành một cơ sở của $V^{*} \otimes W$. Ánh xạ $\Phi(\varepsilon_j \otimes f_i)$ gửi $e_j$ tới $f_i$ và các $e_k$ khác tới 0, nên ma trận của nó là ma trận $E_{ij}$ có một số 1 duy nhất ở vị trí $(i, j)$. $mn$ ma trận này lập thành một cơ sở của các ma trận cỡ $m \times n$, nên các ánh xạ $\Phi(\varepsilon_j \otimes f_i)$ lập thành một cơ sở của $\operatorname{Hom}(V, W)$. Một ánh xạ tuyến tính gửi một cơ sở tới một cơ sở là một đẳng cấu.
:::

::: lean thm:tp-hom
:::

Chứng minh cũng cho biết cách đi ngược lại. Một ánh xạ $T$ có ma trận $[a_{ij}]$ trong hai cơ sở là
$$ T = \Phi\Bigl(\sum_{i, j} a_{ij}\, \varepsilon_j \otimes f_i\Bigr). $$ {#eq:tp-hom-coordinates}

Định lý không còn đúng trong trường hợp vô hạn chiều. Ánh xạ $\Phi$ vẫn đơn ánh, nhưng một tổng hữu hạn $\sum_k \alpha_k \otimes w_k$ cho một ánh xạ có ảnh nằm trong không gian sinh bởi các $w_k$, một ánh xạ có hạng hữu hạn. Ánh xạ đồng nhất của $F[x]$ có hạng vô hạn, nên nó không nằm trong ảnh của $\Phi$.

Hạng của một tensor trong $V^{*} \otimes W$ giờ có một ý nghĩa cho ánh xạ. Một tensor $\sum_{k=1}^{r} \alpha_k \otimes w_k$ cho một ánh xạ có ảnh nằm trong không gian sinh bởi $w_1, \dots, w_r$. Theo @prop:tp-rank-matrix và @eq:tp-hom-coordinates, hạng tensor của $\Phi^{-1}(T)$ là hạng của ma trận của $T$, tức là [[rank-of-map|hạng]] của $T$. Vậy một ánh xạ hạng $r$ là tổng của $r$ ánh xạ hạng 1,
$$ T v = \alpha_1(v) w_1 + \dots + \alpha_r(v) w_r, $$
và không thể dùng ít số hạng hơn. Với các ma trận thực, phân tích giá trị kỳ dị $A = \sum_k \sigma_k u_k v_k^{\mathsf T}$ của A1 (@thm:svd) là một tổng như vậy, với $u_k$ và $v_k$ trực chuẩn.

## Phép co

Một tensor trong $V^{*} \otimes V$ có một vị trí cho một phiếm hàm và một vị trí cho một vectơ, và phiếm hàm có thể “nuốt” vectơ. Ánh xạ song tuyến tính $(\alpha, v) \mapsto \alpha(v)$ cho một ánh xạ tuyến tính trên $V^{*} \otimes V$.

::: definition def:tp-contraction (Phép co)
**Phép co tensor** của $V^{*} \otimes V$ là ánh xạ tuyến tính $c : V^{*} \otimes V \to F$ với $c(\alpha \otimes v) = \alpha(v)$. Tổng quát hơn, trong một tích tensor của nhiều thừa số có chứa $V^{*}$ và $V$, phép co hai thừa số này áp dụng $c$ cho chúng và không thay đổi các thừa số khác.
:::

::: lean def:tp-contraction
:::

Trên một toán tử $T$ của $V$, được đọc như một tensor theo @thm:tp-hom, phép co cho một số quen thuộc.

::: proposition prop:tp-trace-contraction (Vết là một phép co)
Cho $V$ hữu hạn chiều và $T \in \operatorname{End}(V)$. Khi đó $\operatorname{tr} T = c(\Phi^{-1}(T))$.
:::

::: proof
Chọn một cơ sở $e_1, \dots, e_n$ của $V$ và gọi $[a_{ij}]$ là ma trận của $T$. Theo @eq:tp-hom-coordinates với $f_i = e_i$, $\Phi^{-1}(T) = \sum_{i, j} a_{ij}\, \varepsilon_j \otimes e_i$, và
$$ c\Bigl(\sum_{i, j} a_{ij}\, \varepsilon_j \otimes e_i\Bigr) = \sum_{i, j} a_{ij}\, \varepsilon_j(e_i) = \sum_i a_{ii} = \operatorname{tr} T. $$
:::

::: lean prop:tp-trace-contraction
:::

Phép co $c$ và ánh xạ $\Phi$ được định nghĩa không cần cơ sở, nên điều này cho vết của một toán tử mà không phải chọn cơ sở. Trong A1, tính độc lập đó cần đến quy tắc $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ (@prop:similar-trace).

Phép hợp thành các ánh xạ cũng là một phép co. Lấy $\alpha \otimes w \in V^{*} \otimes W$ và $\gamma \otimes u \in W^{*} \otimes U$. Khi đó
$$ \Phi(\gamma \otimes u) \circ \Phi(\alpha \otimes w) \colon v \mapsto \gamma(\alpha(v) w)\, u = \gamma(w)\, \alpha(v)\, u, $$
nên ánh xạ hợp là $\Phi(\gamma(w)\, \alpha \otimes u)$. Phiếm hàm $\gamma$ của ánh xạ thứ hai đã “nuốt” vectơ $w$ của ánh xạ thứ nhất. Theo tính tuyến tính, phép hợp thành là phép co các thừa số ở giữa $W$ và $W^{*}$ trong $V^{*} \otimes W \otimes W^{*} \otimes U$.

Trong tọa độ, một phép co là một tổng theo một chỉ số lặp: $\operatorname{tr} A = \sum_i a_{ii}$ và $(AB)_{ik} = \sum_j a_{ij} b_{jk}$. @fig:tp-contraction cho thấy cùng các phép toán đó bằng hình vẽ, như cách vật lý lượng tử và học máy vẽ chúng. Một tensor là một hộp với một sợi dây cho mỗi vị trí, và một phép co nối hai sợi dây.

::: figure fig:tp-contraction {fig=a2-tp-contraction width=1}
Tensor như hộp và dây. (a) Một ánh xạ $T : V \to W$ như một tensor trong $V^{*} \otimes W$, với một dây $V$ đi vào và một dây $W$ đi ra. (b) Ánh xạ hợp $ST$: dây $W$ của $T$ chạy vào $S$, nơi vị trí $W$ của $T$ được co với vị trí $W^{*}$ của $S$. (c) Vết của $T \in \operatorname{End}(V)$: dây ra được nối với dây vào, không còn dây tự do nào, và kết quả là một số.
:::

Hình (c) cho một chứng minh của $\operatorname{tr}(ST) = \operatorname{tr}(TS)$ với $S : W \to V$ và $T : V \to W$: cả hai đều là vòng kín đi qua hai hộp, đọc từ các điểm xuất phát khác nhau. @exr:tp-trace-cyclic yêu cầu cùng chứng minh đó bằng ký hiệu.

::: check chk:tp-hom
1. $\Phi(\varepsilon_1 \otimes e_2 + \varepsilon_2 \otimes e_2)$ là ma trận nào, với $V = W = F^2$ và cơ sở chính tắc?
2. Hãy tìm $c\bigl((\varepsilon_1 + 2\varepsilon_2) \otimes (3e_1 - e_2)\bigr)$.
3. Hạng của tensor $\Phi^{-1}(I_n)$ trong $V^{*} \otimes V$ với $V = F^n$ là bao nhiêu?
:::
