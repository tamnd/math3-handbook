---
title: Hình cho các hàm tử
source: content/F14-monoidal-categories/03-string-diagrams/08-strd-functors.md
source_hash: "ec0cfaeb"
translator: agent
reviewed_by: ""
---

Các hàm tử $\mathcal{C} \to \mathcal{C}$ lập thành một phạm trù monoidal ngặt với $F \otimes G = F \circ G$, nên ta có thể vẽ chúng. Ta có vẽ được cả các hàm tử giữa những phạm trù khác nhau, như các hàm tử của một phép liên hợp, không?

## Các miền

Được, nếu mỗi miền của hình là một phạm trù. Một *miền* nằm giữa các sợi là một phạm trù. Một *sợi* là một hàm tử, từ phạm trù ở bên phải nó tới phạm trù ở bên trái nó. Một *hộp* là một phép biến đổi tự nhiên. Một từ gồm các sợi $F_1 \, F_2 \cdots F_n$ biểu thị hợp thành $F_1 \circ F_2 \circ \dots \circ F_n$, nên phạm trù ở tận cùng bên phải là nguồn. Từ rỗng trong một miền $\mathcal{C}$ biểu thị hàm tử đồng nhất $1_{\mathcal{C}}$.

Một tầng $(U, \theta, V)$ với $\theta \colon F \Rightarrow F'$ là phép biến đổi tự nhiên $U \theta V \colon U F V \Rightarrow U F' V$, có các thành phần $U(\theta_{V(X)})$. Một biểu đồ là hợp thành của các tầng của nó. Để xét bước hoán đổi, cho $\psi \colon G \Rightarrow G'$ đứng ở bên phải $\theta$, với một hàm tử $V$ ở giữa. Khi đó $(F' V \psi) \circ (\theta V G) = (\theta V G') \circ (F V \psi)$, vì cả hai là hợp thành ngang của $\theta$ và $V \psi$ (@thm:fnt-interchange). Vậy một bước hoán đổi không làm thay đổi phép biến đổi tự nhiên.

Một vật $X$ của $\mathcal{C}$ là một hàm tử từ phạm trù có một cấu xạ tới $\mathcal{C}$. Ta vẽ nó thành một sợi ở đầu bên phải của hình. Khi đó một cấu xạ $X \to X'$ là một hộp trên sợi này.

## Phép liên hợp

Cho $L \colon \mathcal{C} \to \mathcal{D}$ và $R \colon \mathcal{D} \to \mathcal{C}$ là các hàm tử. Một phép biến đổi tự nhiên $\eta \colon 1_{\mathcal{C}} \Rightarrow R L$ không có sợi nào ở trên và có hai sợi ở dưới. Ta vẽ nó thành một sợi uốn cong, đi từ dưới lên là $R$, quay ở trên đỉnh, rồi đi xuống là $L$. Miền ở bên trong cung là $\mathcal{D}$. Cũng như vậy, $\varepsilon \colon L R \Rightarrow 1_{\mathcal{D}}$ là một sợi đi xuống là $L$, quay lại, rồi đi lên là $R$, với $\mathcal{C}$ ở bên trong. @fig:strd-zigzag cho thấy cả hai.

::: figure fig:strd-zigzag {fig=f14-strd-zigzag width=0.95}
Hai đẳng thức zigzag. Miền tô màu là phạm trù $\mathcal{D}$ và miền trắng là $\mathcal{C}$. Bên trái: sợi $L$ quay lên tại $\varepsilon$ và lại quay xuống tại $\eta$, và ta kéo thẳng được nó. Bên phải: cũng như vậy cho $R$, với $\varepsilon$ ở bên phải và $\eta$ ở bên trái.
:::

::: proposition prop:strd-adjunction (Một phép liên hợp là một cặp sợi uốn cong)
Cho $\mathcal{C}$ và $\mathcal{D}$ là các phạm trù nhỏ địa phương với các hàm tử $L \colon \mathcal{C} \to \mathcal{D}$ và $R \colon \mathcal{D} \to \mathcal{C}$.

1. Cho $\eta \colon 1_{\mathcal{C}} \Rightarrow R L$ và $\varepsilon \colon L R \Rightarrow 1_{\mathcal{D}}$ là các phép biến đổi tự nhiên với
$$ (\varepsilon L) \circ (L \eta) = 1_L , \qquad (R \varepsilon) \circ (\eta R) = 1_R . $$ {#eq:strd-zigzag}
Khi đó các ánh xạ $\varphi(h) = R(h) \circ \eta_X$, với $h \colon L(X) \to Y$, lập thành một phép liên hợp $L \dashv R$. Ánh xạ ngược là $\varphi^{-1}(k) = \varepsilon_Y \circ L(k)$, với $k \colon X \to R(Y)$.
2. Mỗi phép liên hợp $L \dashv R$ đến từ đúng một cặp như thế, và cặp này là đơn vị và đối đơn vị của nó.
:::

::: proof
*Phần 1.* Trong hình, $h$ là một hộp với các sợi $L$ và $X$ ở trên và sợi $Y$ ở dưới. Để lập $\varphi(h)$, ta uốn cong sợi $L$ bằng $\eta$, và để lập $\varphi^{-1}(k)$, ta uốn sợi $R$ trở lại bằng $\varepsilon$. Nếu ta làm cả hai việc cho $h$, thì sợi $L$ có hai chỗ quay. Một bước hoán đổi đưa $h$ xuống dưới chỗ quay $\varepsilon$. Khi đó sợi giống như ở bên trái trong @fig:strd-zigzag, và ta kéo thẳng nó. Bằng công thức,
$$ \varepsilon_Y \circ L R(h) \circ L(\eta_X) = h \circ \varepsilon_{L(X)} \circ L(\eta_X) = h . $$
Bước thứ nhất là bước hoán đổi, tức tính tự nhiên của $\varepsilon$, và bước thứ hai là đẳng thức thứ nhất của @eq:strd-zigzag. Với $k \colon X \to R(Y)$, hộp $k$ chuyển lên trên chỗ quay $\eta$, và đẳng thức thứ hai kết thúc tính toán:
$$ R(\varepsilon_Y) \circ R L(k) \circ \eta_X = R(\varepsilon_Y) \circ \eta_{R(Y)} \circ k = k . $$
Vậy hai ánh xạ là nghịch đảo của nhau. Để có @eq:adj-natural, cho $u \colon X' \to X$ và $k \colon Y \to Y'$. Khi đó
$$ \varphi(k \circ h \circ L(u)) = R(k) \circ R(h) \circ R L(u) \circ \eta_{X'} = R(k) \circ R(h) \circ \eta_X \circ u = R(k) \circ \varphi(h) \circ u , $$
trong đó hộp $u$ đã đi qua $\eta$. Vậy $\varphi$ là một phép liên hợp.

*Phần 2.* Cho $\varphi$ là một phép liên hợp, và đặt $\eta_X = \varphi(1_{L(X)})$ và $\varepsilon_Y = \varphi^{-1}(1_{R(Y)})$. Với $h \colon L(X) \to Y$, @eq:adj-natural áp dụng cho hợp thành $h \circ 1_{L(X)}$ dẫn tới $\varphi(h) = R(h) \circ \eta_X$. Cũng như vậy, @eq:adj-natural-inverse cho $\varphi^{-1}(k) = \varepsilon_Y \circ L(k)$. Với $u \colon X' \to X$, cấu xạ $\varphi(L(u))$ là $R L(u) \circ \eta_{X'}$ theo công thức thứ nhất, và nó là $\eta_X \circ u$ theo @eq:adj-natural. Vậy $\eta$ là tự nhiên, và cùng lập luận đó với $\varphi^{-1}$ cho thấy $\varepsilon$ là tự nhiên. Bây giờ $1_{R(Y)} = \varphi(\varepsilon_Y) = R(\varepsilon_Y) \circ \eta_{R(Y)}$ và $1_{L(X)} = \varphi^{-1}(\eta_X) = \varepsilon_{L(X)} \circ L(\eta_X)$. Đó là các đẳng thức @eq:strd-zigzag. Cặp này là duy nhất, vì $\varphi(1_{L(X)}) = \eta_X$ và $\varphi^{-1}(1_{R(Y)}) = \varepsilon_Y$ đúng cho mỗi cặp như trong phần 1.
:::

Đây lại là @thm:adj-unit-counit, và các đẳng thức tam giác là một quy tắc: *một sợi uốn cong có thể được kéo thẳng.*

::: example ex:strd-nested (Hai phép liên hợp)
Cho $L \dashv R$ như trên, và cho $L' \colon \mathcal{D} \to \mathcal{E}$ và $R' \colon \mathcal{E} \to \mathcal{D}$ là phép liên hợp thứ hai $L' \dashv R'$ với $\eta'$ và $\varepsilon'$. Đơn vị của $L' L \dashv R R'$ phải là một hình có các sợi $R \, R' \, L' \, L$ ở dưới. Ta vẽ cung của $\eta'$ ở bên trong cung của $\eta$. Đó là $(R \eta' L) \circ \eta$, và các miền từ ngoài vào trong là $\mathcal{C}$, $\mathcal{D}$ và $\mathcal{E}$. Đối đơn vị $\varepsilon' \circ (L' \varepsilon R')$ là cung của $\varepsilon$ ở bên trong cung của $\varepsilon'$. Trong zigzag của $L' L$, hai sợi song song lần lượt được kéo thẳng (@exr:strd-composite).
:::

## Đơn tử của một phép liên hợp

Một phép liên hợp $L \dashv R$ cho một đơn tử $T = R L$ trên $\mathcal{C}$ với đơn vị $\eta$ và phép nhân $\mu = R \varepsilon L$ (@thm:mnd-from-adjunction). Trong @fig:strd-monad, phép nhân $\mu$ có bốn sợi $R \, L \, R \, L$ ở trên, và $\varepsilon$ nối hai sợi ở giữa.

::: figure fig:strd-monad {fig=f14-strd-monad width=0.95}
Đơn tử $T = R L$ của một phép liên hợp. Miền tô màu là $\mathcal{D}$. Từ trái sang phải: đơn vị $\eta$; phép nhân $\mu = R \varepsilon L$; và hai vế của luật kết hợp, trong đó hai chỗ quay đứng ở những độ cao khác nhau.
:::

Các hình chứng minh các luật của @def:mnd-monad.

- *Luật kết hợp.* Cả $\mu \circ T \mu$ lẫn $\mu \circ \mu T$ đều có sáu sợi ở trên và hai bản sao của $\varepsilon$, một cho các sợi 2 và 3, một cho các sợi 4 và 5. Hai vế khác nhau ở thứ tự của hai bản sao, và đó là một bước hoán đổi.
- *Các luật đơn vị.* Trong $\mu \circ \eta T$, sợi $R$ có hai chỗ quay, và đẳng thức thứ hai của @eq:strd-zigzag cho $1_T$. Trong $\mu \circ T \eta$, sợi $L$ có hai chỗ quay, và đẳng thức thứ nhất cho $1_T$.

::: check chk:strd-functors
1. Miền ở giữa $R$ và $L$ trong hình của $T = R L$ là phạm trù nào, và miền ở bên ngoài là phạm trù nào?
2. Vẽ $\delta = L \eta R \colon L R \Rightarrow L R L R$. Đối đơn tử $L R$ thỏa mãn luật nào nhờ một bước hoán đổi?
:::
