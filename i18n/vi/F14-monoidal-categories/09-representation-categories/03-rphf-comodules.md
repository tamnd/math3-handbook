---
title: "Đối môđun"
source: content/F14-monoidal-categories/09-representation-categories/03-rphf-comodules.md
source_hash: "ee0db0ac"
translator: agent
reviewed_by: ""
---

Một biểu diễn của một nhóm $G$ trên một không gian $V$ có cơ sở $e_1, \dots, e_n$ là một ma trận với các phần tử phụ thuộc vào $g \in G$. Vậy biểu diễn đó cũng là một danh sách gồm $n^2$ hàm $c_{ij}$ trên $G$, với
$$ g e_j = \sum_i c_{ij}(g) \, e_i , \qquad c_{ij}(gh) = \sum_k c_{ik}(g) \, c_{kj}(h) . $$
Đại số nhóm đã biến mất. Ta chỉ cần một không gian các hàm trên $G$ chứa tất cả các $c_{ij}$. Đẳng thức thứ hai là phép đối nhân của các hàm như thế, $\Delta(c_{ij}) = \sum_k c_{ik} \otimes c_{kj}$. Ta có thể làm như vậy đối với những đối đại số nào?

## Định nghĩa

::: definition def:rphf-comodule (Đối môđun và đối đại số con)
Cho $C$ là một [[coalgebra|đối đại số]] trên $K$. Một **đối môđun** phải trên $C$ là một không gian vectơ $V$ cùng với một ánh xạ tuyến tính $\rho \colon V \to V \otimes C$, gọi là *đối tác động*, sao cho
$$ (\rho \otimes 1) \circ \rho = (1 \otimes \Delta) \circ \rho , \qquad (1 \otimes \varepsilon) \circ \rho = 1_V . $$ {#eq:rphf-comodule}
Một ánh xạ đối môđun là một ánh xạ tuyến tính $f \colon V \to W$ thỏa mãn $\rho_W \circ f = (f \otimes 1) \circ \rho_V$. Một *đối môđun con* là một không gian con $U$ của $V$ thỏa mãn $\rho(U) \subseteq U \otimes C$. Một **đối đại số con** của $C$ là một không gian con $D$ thỏa mãn $\Delta(D) \subseteq D \otimes D$.
:::

Thay vào đó, một đối môđun trái có một ánh xạ $V \to C \otimes V$. Trong chương này, “đối môđun” có nghĩa là đối môđun phải. Như đối với phép đối nhân, ta viết $\rho(v) = \sum v_0 \otimes v_1$ với $v_0 \in V$ và $v_1 \in C$. Luật thứ nhất nói rằng $\sum v_0 \otimes v_1 \otimes v_2$ chỉ có một nghĩa, và luật thứ hai là $\sum v_0 \, \varepsilon(v_1) = v$. @fig:rphf-coaction vẽ cả hai luật.

::: figure fig:rphf-coaction {fig=f14-rphf-coaction width=0.95}
Hai luật của một đối môđun. Sợi của $V$ đi thẳng xuống dưới, và mỗi đối tác động cho một sợi của $C$ đi ra bên phải. Bên trái: hai đối tác động nối tiếp nhau bằng một đối tác động theo sau là $\Delta$. Bên phải: một đối tác động có sợi của $C$ kết thúc tại $\varepsilon$ thì có thể bỏ đi.
:::

Cho $V$ có một cơ sở hữu hạn $e_1, \dots, e_n$. Khi đó một ánh xạ tuyến tính $\rho$ được cho bởi các phần tử $c_{ij} \in C$ với $\rho(e_j) = \sum_i e_i \otimes c_{ij}$. Các phần tử này là các *hệ số ma trận* của $V$ trong cơ sở đó. Các luật @eq:rphf-comodule trở thành
$$ \Delta(c_{ij}) = \sum_k c_{ik} \otimes c_{kj} , \qquad \varepsilon(c_{ij}) = \delta_{ij} . $$ {#eq:rphf-coefficients}
Vậy không gian con sinh bởi các $c_{ij}$ là một đối đại số con của $C$. Với $n = 1$ có một hệ số $c$ thỏa mãn $\Delta(c) = c \otimes c$ và $\varepsilon(c) = 1$. Do đó các cấu trúc đối môđun trên $K$ chính là các [[grouplike-element|phần tử kiểu nhóm]] của $C$.

::: example ex:rphf-comodules (Bốn loại đối môđun)
1. *Biểu diễn của một nhóm hữu hạn.* Cho $V$ là một biểu diễn của $G$, và cho $\delta_g \in K^G$ là hàm bằng 1 tại $g$ và bằng 0 tại các phần tử khác. Khi đó $\rho(v) = \sum_g gv \otimes \delta_g$ là một đối tác động của $K^G$. Cả hai vế của luật thứ nhất đều là $\sum_{g, h} ghv \otimes \delta_g \otimes \delta_h$. Vậy các biểu diễn trái của $G$ là các đối môđun phải trên $K^G$.
2. *Không gian phân bậc.* Cho $G$ là một nhóm bất kỳ và $V$ là một đối môđun trên $K[G]$. Viết $\rho(v) = \sum_g v_g \otimes g$. Luật thứ nhất nói rằng $\rho(v_g) = v_g \otimes g$, và luật thứ hai nói rằng $v = \sum_g v_g$. Vậy $V$ là tổng trực tiếp của các không gian $V_g = \{ v : \rho(v) = v \otimes g \}$, và các đối môđun trên $K[G]$ là các không gian phân bậc theo $G$.
3. *Đối môđun chính quy.* Không gian $V = C$ với $\rho = \Delta$ là một đối môđun. Các luật của nó là các luật của đối đại số.
4. *Các hàm trên $\mathbb{Z}/3$.* Cho $C$ là đối đại số các hàm trên $\mathbb{Z}/3$. Đối môđun chính quy có $\Delta(\delta_k) = \sum_a \delta_a \otimes \delta_{k - a}$, nên hệ số $c_{ak}$ là $\delta_{k - a}$. Theo mục 1, đây là biểu diễn với $m \cdot \delta_k = \delta_{k - m}$. Nếu $K$ chứa một căn của đơn vị $\zeta$ có cấp 3 thì các hàm $\chi_j(k) = \zeta^{jk}$ thỏa mãn $\Delta(\chi_j) = \chi_j \otimes \chi_j$, và $C$ là tổng của ba đường thẳng. Trên $\mathbb{Q}$, nó là tổng của đường thẳng gồm các hàm hằng và một mặt phẳng không chứa đối môđun con nhỏ hơn nào ngoài 0.
:::

Mục 1 và mục 2 là hai mặt của cùng một bảng. Các môđun trên $K[G]$ là các đối môđun trên $K^G$, và các môđun trên $K^G$ là các đối môđun trên $K[G]$. Kết quả này đúng một cách tổng quát.

::: proposition prop:rphf-dual-modules (Đối môđun là môđun trên đại số đối ngẫu)
Cho $C$ là một đối đại số và $C^*$ là đại số đối ngẫu của nó với [[convolution-of-linear-maps|tích chập]] $(f f')(c) = \sum f(c_1) f'(c_2)$. Mỗi đối môđun phải $V$ trên $C$ là một môđun trái trên $C^*$ bởi
$$ f v = \sum v_0 \, f(v_1) . $$ {#eq:rphf-dual-action}
Một ánh xạ đối môđun là một ánh xạ môđun. Nếu $C$ hữu hạn chiều thì đây là một đẳng cấu từ phạm trù các $C$-đối môđun phải đến phạm trù các $C^*$-môđun trái, và các đối môđun con tương ứng với các môđun con.
:::

::: proof
Ta có $f (f' v) = \sum f(v_1) f'(v_2) v_0 = (f f') v$, và $\varepsilon v = v$ theo luật thứ hai. Bây giờ cho $c_1, \dots, c_n$ là một cơ sở của $C$ với cơ sở đối ngẫu $c^1, \dots, c^n$. Nếu $V$ là một đối môđun thì
$$ \rho(v) = \sum_i c^i v \otimes c_i . $$ {#eq:rphf-coaction-basis}
Vậy tác động xác định $\rho$. Ngược lại, cho $V$ là một $C^*$-môđun trái, và định nghĩa $\rho$ bởi @eq:rphf-coaction-basis. Áp dụng $1 \otimes f \otimes f'$ vào hai vế của luật thứ nhất. Vế trái trở thành $\sum_{i, k} f(c_k) f'(c_i) \, c^k c^i v = f (f' v)$, vì $f = \sum_k f(c_k) c^k$. Vế phải trở thành $\sum_i (f f')(c_i) c^i v = (f f') v$. Hai vế bằng nhau với mọi $f$ và $f'$, nên luật thứ nhất đúng. Luật thứ hai là $\varepsilon v = v$. Khẳng định về các ánh xạ và về các không gian con suy ra từ @eq:rphf-dual-action và @eq:rphf-coaction-basis.
:::

## Mọi thứ đều hữu hạn

Môđun chính quy của $K[x]$ không phải là hợp của các môđun hữu hạn chiều, vì chỉ riêng $1$ đã sinh ra toàn bộ không gian. Với đối môđun, tình huống này không thể xảy ra. Lý do là $\rho(v)$ là một phần tử của $V \otimes C$, nên nó là một tổng hữu hạn.

::: theorem thm:rphf-finiteness (Định lý cơ bản về đối đại số)
Cho $C$ là một đối đại số trên một trường $K$.

1. Mỗi phần tử của một đối môđun $V$ trên $C$ thuộc một đối môđun con hữu hạn chiều.
2. Mỗi phần tử của $C$ thuộc một đối đại số con hữu hạn chiều.

Vậy mỗi đối môđun là hợp của các đối môđun con hữu hạn chiều của nó, và $C$ là hợp của các đối đại số con hữu hạn chiều của nó. Đây là **định lý cơ bản về đối đại số**.
:::

::: proof
*Phần 1.* Cho $(c_i)$ là một cơ sở của $C$. Viết $\rho(v) = \sum_i v_i \otimes c_i$. Chỉ có hữu hạn $v_i$ khác 0, và ta gọi $U$ là không gian con sinh bởi chúng. Theo luật thứ hai, $v = \sum_i \varepsilon(c_i) v_i \in U$. Ta chỉ ra rằng $\rho(U) \subseteq U \otimes C$. Viết $\Delta(c_i) = \sum_{j, k} a_{ijk} \, c_j \otimes c_k$ với các số $a_{ijk}$. Luật thứ nhất áp dụng cho $v$ là
$$ \sum_k \rho(v_k) \otimes c_k = \sum_i v_i \otimes \Delta(c_i) = \sum_k \Bigl( \sum_{i, j} a_{ijk} \, v_i \otimes c_j \Bigr) \otimes c_k . $$
Các $c_k$ độc lập tuyến tính, nên ta có thể so sánh các nhân tử đứng trước mỗi $c_k$. Do đó $\rho(v_k) = \sum_{i, j} a_{ijk} \, v_i \otimes c_j \in U \otimes C$.

*Phần 2.* Cho $c \in C$. Theo phần 1, $c$ thuộc một đối môđun con hữu hạn chiều $U$ của đối môđun chính quy. Cho $e_1, \dots, e_n$ là một cơ sở của $U$ với các hệ số $c_{ij}$. Theo @eq:rphf-coefficients, không gian con $D$ sinh bởi các hệ số này là một đối đại số con hữu hạn chiều. Áp dụng $\varepsilon \otimes 1$ vào $\Delta(e_j) = \sum_i e_i \otimes c_{ij}$. Ta được $e_j = \sum_i \varepsilon(e_i) c_{ij} \in D$. Vậy $c \in U \subseteq D$.
:::

::: pitfall pit:rphf-infinite-group (Các hàm trên một nhóm vô hạn)
Với một nhóm vô hạn $G$, không gian của tất cả các hàm không phải là một đối đại số với $\Delta(f)(g, h) = f(gh)$. Hàm $(g, h) \mapsto f(gh)$ không nhất thiết là một tổng hữu hạn của các tích $f'(g) f''(h)$. Những hàm $f$ mà hàm $(g, h) \mapsto f(gh)$ là một tổng như thế chính là các hệ số của các biểu diễn hữu hạn chiều, và chúng tạo thành một đối đại số. Chẳng hạn, các đa thức trên $(K, +)$ với một trường vô hạn $K$ là các hàm như thế, và chúng tạo thành một đối đại số với $\Delta(x) = x \otimes 1 + 1 \otimes x$.
:::

## Tích và đối ngẫu của các đối môđun

Đối với đối môđun, các phần của một đại số Hopf đổi vai trò cho nhau. Bây giờ phép nhân cho ta tích tensor.

::: proposition prop:rphf-comodule-tensor (Đối môđun trên một đại số Hopf)
Cho $A$ là một song đại số. Các đối môđun phải trên $A$ lập thành một phạm trù monoidal với
$$ \rho(v \otimes w) = \sum v_0 \otimes w_0 \otimes v_1 w_1 , \qquad \rho(1_K) = 1_K \otimes 1 . $$ {#eq:rphf-comodule-tensor}
Nếu $A$ giao hoán thì phép đổi chỗ là một phép đối xứng. Nếu $A$ là một đại số Hopf và $V$ có một cơ sở $e_1, \dots, e_n$ với các hệ số $c_{ij}$ thì $V^*$ với $\rho(e^i) = \sum_j e^j \otimes S(c_{ij})$ là một vật đối ngẫu trái của $V$.
:::

::: proof
Các luật @eq:rphf-comodule cho $V \otimes W$ nói rằng $\Delta(v_1 w_1) = \Delta(v_1) \Delta(w_1)$ và $\varepsilon(v_1 w_1) = \varepsilon(v_1) \varepsilon(w_1)$ trong các tổng, và hai đẳng thức này đúng trong một song đại số. Phép kết hợp và các phép đơn vị của không gian vectơ là các ánh xạ đối môđun vì phép nhân của $A$ có tính kết hợp với đơn vị $1$. Phép đổi chỗ cần $v_1 w_1 = w_1 v_1$.

Đối với vật đối ngẫu, đặt $d_{ji} = S(c_{ij})$. Theo @thm:hpfm-antipode, $\Delta(d_{ji}) = \sum_k S(c_{kj}) \otimes S(c_{ik}) = \sum_k d_{jk} \otimes d_{ki}$ và $\varepsilon(d_{ji}) = \delta_{ij}$. Vậy $V^*$ là một đối môđun. Các ánh xạ $\operatorname{ev}$ và $\operatorname{coev}$ là các ánh xạ của không gian vectơ, và các đẳng thức zigzag đúng như trong @prop:rphf-dual. Chỉ cần chỉ ra rằng cả hai là các ánh xạ đối môđun. Đối tác động đưa $e^i \otimes e_j$ đến $\sum_{k, l} e^k \otimes e_l \otimes S(c_{ik}) c_{lj}$. Khi lấy giá trị, chỉ các hạng tử với $k = l$ còn lại, và $\sum_k S(c_{ik}) c_{kj} = \varepsilon(c_{ij}) 1 = \delta_{ij} 1$. Vậy $\operatorname{ev}$ là một ánh xạ đối môđun. Đối với $\operatorname{coev}$, đối tác động đưa $\sum_i e_i \otimes e^i$ đến $\sum_{i, k, l} e_k \otimes e^l \otimes c_{ki} S(c_{il})$, và tổng này bằng $\sum_k e_k \otimes e^k \otimes 1$.
:::

Với $A = K^G$, hàm $v_1 w_1$ là một tích của các giá trị, nên @eq:rphf-comodule-tensor lại là $g (v \otimes w) = gv \otimes gw$. Với $A = K[G]$, đó là tích tensor của các không gian phân bậc.

::: check chk:rphf-comodules
1. Đối môđun nào trên $K[x]$, với $x$ nguyên thủy, có các hệ số $\begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}$? Kiểm tra @eq:rphf-coefficients.
2. Tìm đối đại số con của $K[x]$ sinh bởi $x^2$.
3. Chứng minh của @thm:rphf-finiteness dùng giả thiết $K$ là một trường ở chỗ nào?
:::
