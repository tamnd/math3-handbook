---
title: "Lời giải"
source: content/G13-schemes/10-smooth-morphisms/solutions.md
source_hash: "b7e04105"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:smo-opening
1. Ta có $f(1 + \varepsilon) = (1 + 4\varepsilon) + (1 + \varepsilon) = 2 + 5\varepsilon$. Vậy $f'(1) = 5$ trong $\mathbb{Z}/6$.
2. Với mọi $u$, vì $(a + u\varepsilon)^p = a^p + pa^{p - 1}u\varepsilon = a^p$.
3. Các đạo hàm của $xy$ là $y$ và $x$. Tại $(0, 0)$, mỗi vectơ là một vectơ tiếp xúc. Tại $(1, 0)$, điều kiện là $v = 0$, nên các vectơ tiếp xúc là các vectơ $(u, 0)$.
4. Không. Đạo hàm của $x^5 - x$ là $5x^4 - 1 = -1$. Đạo hàm thuộc về đa thức chứ không thuộc về hàm trên $\mathbb{F}_5$.
:::

::: answer chk:smo-kaehler
1. Với $B = A/I$, mọi $db$ là $0$, vì mỗi $b$ đến từ $A$. Với $B = A[x]/(x^2 - x)$, quan hệ là $(2x - 1)\,dx = 0$. Vì $(2x - 1)^2 = 4(x^2 - x) + 1 = 1$ nên thừa số này là một phần tử khả nghịch. Vậy $\Omega_{B/A} = 0$ trong cả hai trường hợp.
2. Lấy $\omega = x\,dy = -y\,dx$. Khi đó $x\omega = -xy\,dx = 0$ và $y\omega = xy\,dy = 0$. Nếu $\omega = 0$ thì $(0, x) = c\,(y, x)$ với một $c \in B$ nào đó. Từ $cy = 0$ ta được $c \in (x)$, và từ $cx = x$ ta được $c - 1 \in (y)$. Khi đó $1 \in (x, y)$, và điều này sai.
3. Quy tắc tích cho $d(b^p) = pb^{p - 1}\,db = 0$.
4. Ta có $\delta(x^2) = y^2 - x^2 = (y - x)(y + x) \equiv 2x\,(y - x)$, vì $y + x = 2x + (y - x)$. Vậy $d(x^2) = 2x\,dx$.
:::

::: answer chk:smo-sequences
1. Với $C = \mathbb{Z}[x, y]$, dãy là $0 \to C\,dx \to C\,dx \oplus C\,dy \to C\,dy \to 0$. Nó khớp và chẻ ra.
2. Ở đây $J/J^2 = k \cdot x$, $C \otimes_B \Omega_{B/A} = k\,dx$, và $\Omega_{k/k} = 0$. Ánh xạ $\beta$ gửi $x$ đến $dx$ và là một đẳng cấu. Ánh xạ $s$ là phép bao hàm $k \to k[x]/(x^2)$.
3. Một đồng cấu vành $\mathbb{F}_p \to \mathbb{Z}/p^2$ gửi $p = 0$ đến $p \neq 0$, nên không có đồng cấu nào như vậy. Ánh xạ $\beta$ đi từ $(p)/(p^2) \cong \mathbb{F}_p$ đến $\mathbb{F}_p \otimes \Omega_{\mathbb{Z}/\mathbb{Z}} = 0$. Nó không phải là đơn ánh, đúng như định lý nói.
4. Ta có $\Omega_{B/k} = B\,dx/(nx^{n - 1}dx)$. Với $n = 1$, nó là $0$, và môđun này không tự do hạng $1$ trên $B = k$. Với $n \ge 2$, ta có $x^{n - 1} \neq 0$. Vậy $\Omega_{B/k}$ là tự do hạng $1$ khi và chỉ khi $n = 0$ trong $k$. Trong mọi trường hợp, câu trả lời là: các đặc số chia hết $n$.
:::

::: answer chk:smo-fields
1. Một cơ sở là $dx$, và $y^2 = x^3 - x$ cho $dy = \frac{3x^2 - 1}{2y}\,dx$.
2. Với $\mathbb{F}_p$, số chiều là $2$, với cơ sở $ds$, $dt$. Với $\mathbb{F}_p(s)$, nó là $1$, với cơ sở $dt$. Với $\mathbb{F}_p(s^p, t^p)$, nó là $2$: theo @eq:smo-first, ta chỉ chia $\Omega_{K/\mathbb{F}_p}$ cho $d(s^p) = 0$ và $d(t^p) = 0$.
3. Chứng minh dùng $g'(\theta) \neq 0$. Với một $\theta$ không tách được, giá trị này là $0$, và khi đó một phép suy dẫn của $L$ có thể không có mở rộng nào, hoặc có nhiều hơn một mở rộng.
:::

::: answer chk:smo-sheaf
1. Bó này là $0$ trong cả hai trường hợp. Với một phép nhúng mở, đường chéo là một đẳng cấu, và iđêan của nó là $0$. Với một phép nhúng đóng, ta có $\Omega_{B/B'} = 0$ cho thương $B$ của $B'$.
2. Ta có $\theta(dt) = (-x_1/x_0^2, 1/x_0) = x_0^{-2}(-x_1, x_0)$. Vậy qua $\Omega_{P/A} \cong \mathcal{O}(-2)$, ánh xạ $\theta$ là $h \mapsto (-x_1h, x_0h)$. Cùng công thức này đúng trên $U_1$, vì $\theta(ds) = -x_1^{-2}(-x_1, x_0)$.
3. Phép chiếu $p : X \to Y$ cho $p^\ast\Omega_{Y/S} \to \Omega_{X/S}$. Đối hạt nhân là $\Omega_{X/Y} \cong q^\ast\Omega_{Z/S}$, theo phần 1 và phần 3 của @prop:smo-sheaf-rules.
4. Đó là không gian vectơ $(x, y)/(x, y)^2$ trên $k$, có số chiều $2$ với cơ sở $x$, $y$.
:::

::: answer chk:smo-smooth
1. Đúng với các vành $A$ mà trong đó $2$ là một phần tử khả nghịch, và chỉ với chúng. Nếu $2$ khả nghịch thì đạo hàm $2x$ khả nghịch trong $B$, vì $(2x)^2 = 8$. Nếu $2$ không khả nghịch thì $2 \in \mathfrak{p}$ với một iđêan nguyên tố $\mathfrak{p}$ nào đó của $A$. Thớ trên $\mathfrak{p}$ là $\operatorname{Spec}\kappa[x]/(x^2)$ với $\kappa$ có đặc số $2$. Nó có số chiều $0$, và $\Omega$ có hạng $1$. Vậy nó không trơn trên $\kappa$ (@thm:smo-regular). Trong ba vành, chỉ $\mathbb{Z}[1/2]$ thỏa mãn.
2. Trên $\operatorname{Spec} A$, lấy $A[x, y]/(xy - 1)$ với $n = 2$ và $r = 1$. Đạo hàm $\partial/\partial y = x$ là một phần tử khả nghịch. Số chiều tương đối là $1$.
3. Đúng ở những nơi $x \neq 0$, và chỉ ở đó. Ta có $B = k[x][y]/(xy)$ và $\Omega_{B/k[x]} = B\,dy/(x\,dy)$. Với $x \neq 0$, phép chiếu là một phép nhúng mở. Với $x = 0$, thớ thặng dư của $\Omega$ có số chiều $1$. Giả sử phép chiếu trơn tại một điểm đóng có $x = 0$. Gần điểm này, đường cong có điểm nút được cho bởi $n - 1$ phương trình với $n$ biến trên $k[x]$. Theo @thm:kpit-height, vành địa phương của nó có số chiều ít nhất là $(n + 1) - (n - 1) = 2$. Nhưng đường cong này có số chiều $1$. Các điểm trơn tạo thành một tập mở, nên không có điểm trơn nào có $x = 0$.
4. Có. Lấy $S = \mathbb{A}^1_k$, $X = \mathbb{A}^d \times \mathbb{G}_m$ với phép chiếu đến $\mathbb{G}_m \subset S$, và cho $S'$ là gốc tọa độ. Lược đồ rỗng trơn với số chiều tương đối $d$ với mỗi $d$, vì không có điểm nào để kiểm tra.
:::

::: answer chk:smo-regular
1. Cả hai đều không. Cho $\mathfrak{n} = (2, x - 1)$ trong $\mathbb{Z}[x]$. Khi đó $x^2 - 5 = (x - 1)^2 + 2(x - 1) - 4 \in \mathfrak{n}^2$. Vành $\mathbb{Z}[x]_{\mathfrak{n}}$ là chính quy, nên theo @cor:rlr-hypersurface thương không chính quy. Thớ trên $2$ là $\operatorname{Spec}\mathbb{F}_2[x]/(x - 1)^2$. Nó không rút gọn, nên nó không trơn trên $\mathbb{F}_2$, theo phần 2 của @thm:smo-regular.
2. Mọi vành địa phương là chính quy, nên chúng là các miền nguyên (@thm:rlr-domain). Một hàm lũy linh bằng $0$ trong mỗi vành địa phương, nên $X$ là rút gọn. Nếu hai thành phần bất khả quy gặp nhau tại $x$ thì $\mathcal{O}_{X,x}$ có hai iđêan nguyên tố tối tiểu. Điều này không thể xảy ra trong một miền nguyên. Một $X$ Noether có hữu hạn thành phần, và ở đây chúng rời nhau và đóng. Vậy một $X$ liên thông có đúng một thành phần, và $X$ là nguyên (@prop:schm-integral).
3. Với $f = y^2 - x^3 - tx$ trong đặc số $2$, các đạo hàm là $\partial f/\partial y = 0$ và $\partial f/\partial x = x^2 + t$. Chúng triệt tiêu với $x^2 = t$. Khi đó $y^2 = x(x^2 + t) = 0$, nên $y = 0$. Đây là một điểm đóng duy nhất $z$ với iđêan tối đại $\mathfrak{m} = (x^2 + t, y)$ và trường thặng dư $k(\sqrt{t})$. Trong vành địa phương của mặt phẳng, $x$ khả nghịch, và $f = y^2 - x(x^2 + t)$ không nằm trong $\mathfrak{m}^2$. Vậy đường cong chính quy tại $z$ (@cor:rlr-hypersurface).
4. Trường thặng dư $\kappa = k(t^{1/p})$ không tách được trên $k$. Vậy $\Omega_{\kappa/k}$ có số chiều $1$, còn $\operatorname{trdeg}_k\kappa = 0$.
:::

::: answer chk:smo-etale
1. Đạo hàm là $3(x^2 - 1)$. Vậy cấu xạ là étale bên ngoài $x = 1$ và $x = -1$. Ảnh của các điểm này là $-2$ và $2$.
2. Cấu xạ thứ nhất là étale, vì đạo hàm là $-1$. Với cấu xạ thứ hai, đạo hàm là $0$, và $x^p - 1 = (x - 1)^p$. Nó không étale.
3. Modulo $x^2 - x + 5$, ta có $(2x - 1)^2 = 4(x^2 - x) + 1 = -19$. Vậy đạo hàm $2x - 1$ khả nghịch khi và chỉ khi $p \neq 19$.
4. Trên $xy = 1$, lấy $x$, vì $dy = -x^{-2}\,dx$. Trên mặt phẳng bỏ đi gốc tọa độ, lấy $x$ và $y$: phép bao hàm vào $\mathbb{A}^2_k$ là một phép nhúng mở.
:::

::: answer chk:smo-lifting
1. Có $4$ nghiệm modulo $3$, đó là $(0, \pm 1)$ và $(\pm 1, 0)$. Mỗi bước từ $3$ đến $9$ và từ $9$ đến $27$ nhân số nghiệm với $3$. Vậy ta được $36$.
2. Không, các bình phương modulo $8$ là $0$, $1$ và $4$. Đạo hàm $2x$ bằng $0$ modulo $2$. Vậy $\operatorname{Spec}\mathbb{Z}_2[x]/(x^2 - 5)$ không trơn trên $\mathbb{Z}_2$ tại điểm của thớ đóng.
3. Cho $X$ là một lược đồ con mở của $S$. Một phép nâng là một sự phân tích của cấu xạ $T \to S$ đã cho qua $X$. Các điểm của $T$ là các điểm của $T_0$, và chúng đi vào $X$. Vậy có đúng một sự phân tích, và một phép nhúng mở là étale.
4. Cho $R = k[t]/(t^3)$, $I = (t^2)$, và cho $T_0$ đi đến đường cong có điểm nút qua $x \mapsto t$, $y \mapsto t$. Điều này được phép vì $t^2 = 0$ trong $R/I$. Một phép nâng gửi $x$ đến $t + at^2$ và $y$ đến $t + bt^2$ với $a, b \in k$. Tích là $t^2 \neq 0$ trong $R$. Vậy không có phép nâng nào. Vì $T$ chỉ có một điểm nên cũng không có phép nâng nào gần điểm này.
:::

::: answer chk:smo-canonical
1. Cho $e_1, e_2$ là một cơ sở của $\mathcal{E}$ và $l$ là một cơ sở của $\mathcal{L}$ trên một tập mở. Gửi $(e_1 \otimes l) \wedge (e_2 \otimes l)$ đến $(e_1 \wedge e_2) \otimes (l \otimes l)$. Nếu $l$ trở thành $ul$ thì cả hai vế được nhân với $u^2$. Nếu các $e_i$ thay đổi theo một ma trận thì cả hai vế được nhân với định thức của nó. Vậy các ánh xạ dán lại được.
2. Ta có $\omega_Y \cong \mathcal{O}(d - 5)|_Y$, và bó này tầm thường với $d = 5$. Với các $d$ khác, nó không tầm thường. Để thấy điều này, cho $m = d - 5 \neq 0$ và giả sử $\mathcal{O}(m)|_Y \cong \mathcal{O}_Y$. Ta có thể lấy $k$ đóng đại số, và $m > 0$, vì đối ngẫu cũng tầm thường. Các lát cắt $x_i^m$ trở thành các hàm trên $Y$. Trên một thành phần liên thông $Y'$, chúng là các hằng số $c_i$ (@prop:vlc-constants). Vậy $c_ix_j^m = c_jx_i^m$ trên $Y'$, và không phải tất cả các $c_i$ đều bằng $0$. Do đó $Y'$ là hữu hạn. Nhưng số chiều của nó là $3$.
3. Hệ quả với $n = 2$ và $d = 1$ cho $\mathcal{O}(-2)|_Y$. Đường thẳng này đẳng cấu với $\mathbb{P}^1_k$, và $\omega_{\mathbb{P}^1_k} \cong \mathcal{O}(-2)$.
4. Các đạo hàm là $3x_i^2$. Trên $\mathbb{F}_2$ và $\mathbb{F}_5$, chúng không có không điểm chung, và đường cong là trơn. Trên $\mathbb{F}_3$, dạng này là $(x_0 + x_1 + x_2)^3$, và đường cong không trơn.
:::

::: answer chk:smo-link-g4
1. Có, vì ở đó đạo hàm $(2x, 2y)$ là $(2, 2i) \neq 0$. Giá trị là $1 + i^2 = 0$. Thớ là $x^2 + y^2 = (x + iy)(x - iy) = 0$. Đây là hợp của hai đường thẳng, và điểm đang xét nằm trên một trong hai đường đó.
2. Không. Đạo hàm $3x^2$ là $0$ tại $0$, nên thớ thặng dư của $\Omega$ có số chiều $1$ ở đó. Một phép đồng phôi trên các điểm thực không nói gì về điều này.
:::

::: answer chk:smo-computing
1. Các đạo hàm của $y^2 - x^3 - 1$ là $2y$ và $-3x^2$. Với $p \ge 5$, một không điểm chung có $x = y = 0$, và điểm này không nằm trên đường cong. Với $p = 2$, điểm $(0, 1)$ là kỳ dị. Với $p = 3$, điểm $(-1, 0)$ là kỳ dị. Vậy các số nguyên tố xấu là $2$ và $3$.
2. Ở đây $e = 1$ và $\partial g/\partial y = 1$. Vậy $R_1 = 1$ và $N = 1$, và không có số nguyên tố xấu nào.
3. Trong mặt phẳng afin, $2x = 2y = 0$ trên đường cong chỉ có thể xảy ra với $p = 2$, khi đó phương trình là $(x + y + 1)^2 = 0$. Vậy $2$ là số nguyên tố xấu duy nhất. Với bao đóng $x^2 + y^2 = z^2$, các đạo hàm $2x$, $2y$, $-2z$ không có không điểm chung khi $p$ lẻ. Vậy câu trả lời vẫn là $2$.
4. Ta được $16Y^2 = 16X^3 - X$. Trên $\mathbb{F}_2$, đây là đường thẳng $X = 0$, và nó trơn. Bao đóng xạ ảnh là $16Y^2Z = 16X^3 - XZ^2$, và trên $\mathbb{F}_2$ nó là $XZ^2 = 0$. Lược đồ này kỳ dị: đường thẳng $Z = 0$ xuất hiện hai lần. Vậy phần afin có thể che giấu một số nguyên tố xấu. Câu hỏi cuối nói về mọi phương trình bậc ba của đường cong xạ ảnh. Để có câu trả lời “không”, bạn cần một con số tính được từ mỗi phương trình, chứa các số nguyên tố xấu, và thay đổi một cách kiểm soát được khi đổi tọa độ. Với các phương trình bậc ba, biệt thức có tính chất này. Lý thuyết các đường cong elliptic cho thấy theo cách này rằng câu trả lời là “không”. Ta không chứng minh điều đó ở đây.
:::

## Bài tập

::: solution exr:smo-seven
Theo @eq:smo-dual, $(a + \varepsilon)^7 = a^7 + 7a^6\varepsilon = a^7$, và $a^7 = a$ theo định lý Fermat. Vậy $x^7$ có giá trị $a$ và đạo hàm $0$ tại mỗi $a$. Với $x^7 - x$, ta được $a - (a + \varepsilon) = 6\varepsilon$, nên giá trị là $0$ và đạo hàm là $-1$.

Cấu xạ $x \mapsto f(x)$ là $\operatorname{Spec}\mathbb{F}_7[t][x]/(f(x) - t) \to \operatorname{Spec}\mathbb{F}_7[t]$. Với $f = x^7$, quan hệ là $0 \cdot dx = 0$. Vậy $\Omega$ là tự do hạng $1$, và cấu xạ không étale tại điểm nào. Với $f = x^7 - x$, đạo hàm là phần tử khả nghịch $-1$, và cấu xạ là étale tại mỗi điểm.
:::

::: solution exr:smo-double-point
Theo @prop:smo-jacobian, $\Omega_{B/k} = B\,dx/(2x\,dx)$. Trong đặc số $2$, quan hệ là $0$, nên $\Omega_{B/k} = B\,dx$ là tự do hạng $1$, có số chiều $2$ trên $k$. Trong đặc số $3$, số $2$ khả nghịch, nên $x\,dx = 0$. Môđun là $k\,dx$, có số chiều $1$. Điều này cũng đúng trong mỗi đặc số khác $2$. Một $B$-môđun tự do hạng hữu hạn có số chiều chẵn trên $k$, nên $\Omega_{B/k}$ chỉ tự do trong đặc số $2$.
:::

::: solution exr:smo-nodal-five
Cho $g = y^2 - x^3 - x^2$. Các đạo hàm là $2y$ và $-3x^2 - 2x = -x(3x + 2)$. Theo @thm:smo-regular, $X$ không trơn đúng tại các không điểm chung nằm trên $X$. Các điểm đó có $y = 0$, và $x = 0$ hoặc $3x = -2 = 3$, tức là $x = 1$. Tại $(1, 0)$, ta có $g = -2 \neq 0$. Vậy điểm duy nhất là $(0, 0)$.

Tại $(0, 0)$, mọi vectơ $(u, v)$ là vectơ tiếp xúc. Tại $(-1, 0)$, ta có $\partial g/\partial x = -3 + 2 = -1$, nên điều kiện là $u = 0$. Các vectơ tiếp xúc là các vectơ $(0, v)$.
:::

::: solution exr:smo-cubic-quintic
1. Theo @cor:smo-hypersurface với $n = 2$, ta được $\mathcal{O}(d - 3)|_Y$. Đây là $\mathcal{O}_Y$ với đường cong bậc ba và $\mathcal{O}(2)|_Y$ với đường cong bậc năm.
2. Các đạo hàm là $5x_i^4$. Với $p \neq 5$, chúng không có không điểm chung trong $\mathbb{P}^2$, nên đường cong trơn trên $\mathbb{F}_p$. Với $p = 5$, dạng này là $(x_0 + x_1 + x_2)^5$. Đường cong không rút gọn, nên nó không trơn (@thm:smo-regular). Câu trả lời là: mọi $p \neq 5$.
:::

::: solution exr:smo-quadratic-rings
1. Ta có $B = \mathbb{Z}[x]/(x^2 - d)$, nên $\Omega_{B/\mathbb{Z}} \cong B/(2\sqrt{d})$. Iđêan này có các phần tử $2\sqrt{d}(a + b\sqrt{d}) = 2db + 2a\sqrt{d}$. Vậy như một nhóm, $\Omega_{B/\mathbb{Z}} \cong \mathbb{Z}/2d \oplus \mathbb{Z}/2$, với $4\lvert d\rvert$ phần tử. Độ dài của một nhóm abel hữu hạn là số các thừa số nguyên tố trong cấp của nó. Vậy ở đây nó là số các thừa số nguyên tố của $4d$, tính cả bội. Với $d = -1$, đây là @ex:smo-gaussian.
2. Trên các số nguyên tố $p$ không chia hết $2d$, đạo hàm $2\sqrt{d}$ khả nghịch, vì bình phương của nó là $4d$. Vậy cấu xạ là étale ở đó. Nếu $p \mid 2d$ thì $\Omega_{B/\mathbb{Z}} \otimes \mathbb{F}_p \neq 0$. Vậy cấu xạ phân nhánh tại một điểm nào đó trên $p$.
3. Số $\varphi = \frac{1 + \sqrt{5}}{2}$ là một nghiệm của $x^2 - x - 1$, với đạo hàm $2\varphi - 1 = \sqrt{5}$. Vậy $\Omega \cong \mathbb{Z}[\varphi]/(\sqrt{5})$ có $5$ phần tử và độ dài $1$. Cấu xạ là étale bên ngoài số nguyên tố $5$. Với $\mathbb{Z}[\sqrt{5}]$, có $20$ phần tử, độ dài là $3$, và số nguyên tố $2$ cũng phân nhánh. Hai vành bằng nhau sau khi ta làm cho $2$ khả nghịch. Vành lớn hơn chính quy trên $2$, vì nó étale trên $\mathbb{Z}$ ở đó, còn vành nhỏ hơn thì không, theo câu hỏi 1 của @chk:smo-regular.
:::

::: solution exr:smo-conic-three
Các đạo hàm của $F = x^2 + y^2 - 3z^2$ là $2x$, $2y$ và $-6z$. Một cấu xạ trơn có các thớ trơn (@prop:smo-permanence). Ngược lại, cho một đạo hàm của phương trình trong một mảnh khác $0$ tại một điểm. Khi đó cấu xạ trơn ở đó, theo @lem:smo-minor.

Vậy ta xét các mảnh. Trong mảnh $z = 1$, các đạo hàm là $2x$ và $2y$. Với $p \ge 5$ và trong đặc số $0$, chúng chỉ triệt tiêu tại gốc tọa độ, và ở đó $-3 \neq 0$. Với $p = 3$, chúng triệt tiêu tại gốc tọa độ, và điểm này nằm trên đường conic. Trong mảnh $x = 1$, phương trình là $1 + y^2 - 3z^2 = 0$ với các đạo hàm $2y$ và $-6z$. Với $p = 3$, cả hai triệt tiêu khi $y = 0$, nhưng khi đó $1 = 0$. Với $p \ge 5$, cả hai chỉ triệt tiêu tại $y = z = 0$, và $1 \neq 0$. Mảnh $y = 1$ cũng như vậy.

Với $p = 2$, phương trình là $(x + y + z)^2 = 0$. Thớ không rút gọn tại bất kỳ điểm nào, nên nó không trơn ở điểm nào. Vậy $2$ và $3$ là các số nguyên tố xấu của $X$ và của phần afin. Các điểm mà tại đó $X \to \operatorname{Spec}\mathbb{Z}$ không trơn là mọi điểm của thớ trên $2$, và điểm $(0 : 0 : 1)$ trên $3$.
:::

::: solution exr:smo-etale-field
Một hợp rời như trong bài tập là étale theo @ex:smo-etale, và nó có kiểu hữu hạn.

Cho $X$ là étale và có kiểu hữu hạn trên $k$. Theo @prop:smo-unramified, mỗi vành địa phương $\mathcal{O}_{X,x}$ là một trường, đó là $\kappa(x)$, và nó hữu hạn và tách được trên $k$. Cho $U = \operatorname{Spec} B$ là một tập mở afin. Vành $B$ là Noether, và mỗi iđêan nguyên tố là tối đại, vì mọi vành địa phương là trường. Vậy $B$ là Artin, và theo @thm:nart-structure nó là một tích hữu hạn của các vành địa phương $B_i = \kappa(x_i)$ của nó. Vậy $U$ là một không gian rời rạc hữu hạn. Vì $X$ là hợp của hữu hạn tập $U$ như vậy nên nó cũng là một không gian rời rạc hữu hạn. Do đó nó là hợp rời của các điểm $\operatorname{Spec}\kappa(x)$ của nó.
:::

::: hint exr:smo-composition
Trước hết hãy làm cho các tập mở afin cho $f$ và $g$ trùng nhau trên $Y$. Sau đó viết hai cách trình bày thành một. Ma trận Jacobi có một khối gồm các số không.
:::

::: solution exr:smo-composition
*Các tập afin chung.* Cho $y = f(x)$. Có một tập mở afin $\operatorname{Spec} B \ni y$ trong $Y$ với $B$ trơn chuẩn trên một vành $A$, trong đó $\operatorname{Spec} A \subseteq S$. Có một tập mở afin $\operatorname{Spec} B' \ni y$ và một tập mở afin $\operatorname{Spec} C' \ni x$ trên nó, với $C'$ trơn chuẩn trên $B'$. Theo phần 3 của @prop:schm-basis, có một tập mở $W \ni y$ trong phần giao là tập mở cơ bản trong cả hai. Vậy $W = \operatorname{Spec} B_b = \operatorname{Spec} B'_{b'}$ với một $b \in B$ và một $b' \in B'$ nào đó. Theo @lem:smo-minor, vành $B_b$ là trơn chuẩn trên $A$. Phép đổi cơ sở $C = C'_{b'}$ là trơn chuẩn trên $B'_{b'} = B_b$, và $x \in \operatorname{Spec} C$. Vậy ta có thể viết $B$ thay cho $B_b$.

*Một cách trình bày.* Cho $B = A[x_1, \dots, x_n]/(f_1, \dots, f_r)$ và $C = B[y_1, \dots, y_m]/(g_1, \dots, g_q)$. Nâng các hệ số của các $g_i$ lên các đa thức trong $A[x_1, \dots, x_n]$. Điều này cho $G_i \in A[x_1, \dots, x_n, y_1, \dots, y_m]$ và
$$ C = A[x_1, \dots, x_n, y_1, \dots, y_m]/(f_1, \dots, f_r, G_1, \dots, G_q) . $$
Lấy định thức con ứng với các biến $x_1, \dots, x_r, y_1, \dots, y_q$. Các $f_i$ không chứa các $y_j$, nên ma trận là
$$ \begin{pmatrix} \partial f_i/\partial x_j & 0 \\ \partial G_i/\partial x_j & \partial G_i/\partial y_j \end{pmatrix} . $$
Định thức của nó là tích của hai định thức con đã cho, nên nó khả nghịch trong $C$. Do đó $C$ là trơn chuẩn trên $A$. Số chiều tương đối là $(n + m) - (r + q) = (n - r) + (m - q)$.
:::

::: solution exr:smo-product-map
Nguồn là $\operatorname{Spec} k[t][x, y]/(xy - t)$ trên $\operatorname{Spec} k[t]$, và các đạo hàm là $y$ và $x$. Bên ngoài gốc tọa độ, một trong hai đạo hàm khác $0$. Vậy ở đó $m$ trơn với số chiều tương đối $2 - 1 = 1$ (@lem:smo-minor). Tại gốc tọa độ, thớ thặng dư của $\Omega$ có số chiều $2$. Nếu $m$ trơn tại gốc tọa độ thì $\Omega$ là tự do gần đó, với hạng $2$. Nhưng mỗi lân cận của gốc tọa độ có những điểm khác, và ở đó hạng là $1$. Vậy $m$ không trơn tại gốc tọa độ.

Với $x^2y$, các đạo hàm là $2xy$ và $x^2$. Nếu $x \neq 0$ tại một điểm thì ở đó cấu xạ trơn với số chiều tương đối $1$. Nếu $x = 0$ thì cả hai đạo hàm là $0$, và hạng của $\Omega$ là $2$. Mỗi lân cận của một điểm như vậy có các điểm với $x \neq 0$, và ở đó hạng là $1$. Như trước, cấu xạ không trơn ở đó. Vậy tập các điểm trơn đúng bằng $D(x)$, trong mỗi đặc số.
:::

::: solution exr:smo-products
1. Các phép chiếu cho các cấu xạ từ $p^\ast\Omega_{X/S}$ và $q^\ast\Omega_{Y/S}$ đến $\Omega_{X \times_S Y/S}$ (@prop:smo-sheaf-rules), nên chúng cho một cấu xạ từ tổng. Chỉ cần chứng tỏ rằng nó là một đẳng cấu trên các tập mở afin $\operatorname{Spec} B \times_{\operatorname{Spec} A}\operatorname{Spec} C$, vì chúng phủ tích. Cho $B = A[x_i]/(f_j)$ và $C = A[y_l]/(g_m)$ với các tập biến và các tập phương trình bất kỳ. Khi đó $B \otimes_A C = A[x_i, y_l]/(f_j, g_m)$. Theo @prop:smo-jacobian, môđun các vi phân của nó có các phần tử sinh $dx_i$, $dy_l$ và các quan hệ $df_j = 0$, $dg_m = 0$. Các quan hệ thứ nhất chỉ chứa các $dx_i$, và các quan hệ thứ hai chỉ chứa các $dy_l$. Vậy môđun này là tổng của $\Omega_{B/A} \otimes_A C$ và $B \otimes_A \Omega_{C/A}$.
2. Tích là trơn trên $k$ với số chiều tương đối $a + b$ (@prop:smo-permanence). Áp dụng @lem:smo-det cho tổng trong phần 1. Kéo lùi của một định thức là định thức của kéo lùi, vì một cơ sở đi đến một cơ sở. Điều này cho $\omega_{X \times Y} \cong p^\ast\omega_X \otimes q^\ast\omega_Y$. Với $\mathbb{P}^1_k \times \mathbb{P}^1_k$, ta được $p^\ast\mathcal{O}(-2) \otimes q^\ast\mathcal{O}(-2)$.
:::

::: solution exr:smo-lean
Tên `Ω[S⁄R]` là ký hiệu của Mathlib cho `KaehlerDifferential R S`. Cơ sở gồm các vi phân của các biến là `KaehlerDifferential.mvPolynomialBasis`.

```lean
import Mathlib.RingTheory.Kaehler.Polynomial

open KaehlerDifferential in
example (R I : Type*) [CommRing R] :
    Module.Free (MvPolynomial I R) (Ω[MvPolynomial I R⁄R]) :=
  Module.Free.of_basis (KaehlerDifferential.mvPolynomialBasis R I)
```

Trên giấy: một phép suy dẫn $D$ của $B = R[x_i : i \in I]$ trên $R$ vào một môđun $M$ được cho bởi các phần tử $D(x_i)$, và mỗi cách chọn các phần tử $m_i \in M$ đều xuất hiện, với $D(f) = \sum_i (\partial f/\partial x_i)\,m_i$. Vậy môđun tự do với cơ sở $dx_i$ có tính chất phổ dụng của $\Omega_{B/R}$. Đây là @prop:smo-jacobian khi không có phương trình, và $I$ có thể vô hạn.
:::

::: solution exr:smo-fifty
1. Chương trình (hoặc con số trong phần 2) cho các số nguyên tố xấu. Chẳng hạn, $a = -1$, $b = 0$ cho $37$, và $a = 2$, $b = 3$ cho $5, 7, 29$. Số nguyên tố $3$ là xấu với $10$ đường cong có $a = 0$ và không xấu với đường cong nào khác. Đúng $18$ đường cong chỉ có một số nguyên tố xấu. Số nguyên tố xấu lớn nhất là $36899$, với $a = -1$ và $b = 9$.

2. Đạo hàm của $g = y^2 + y - x^3 - ax - b$ theo $y$ là $2y + 1$. Với $p = 2$, nó là $1$, nên $2$ không bao giờ xấu. Số $64a^3 + 27(4b + 1)^2$ là lẻ, nên khẳng định đúng với $p = 2$. Cho $p$ lẻ, và đặt $c = 4b + 1$. Một điểm kỳ dị có $y = -1/2$, và $4g = (2y + 1)^2 - (4x^3 + 4ax + c)$. Vậy $x$ là một nghiệm của $h = 4x^3 + 4ax + c$ và của đạo hàm $3x^2 + a = h'/4$. Ngược lại, mỗi nghiệm chung cho một điểm kỳ dị. Vậy $p$ là xấu khi và chỉ khi $h$ có một nghiệm bội trên $\overline{\mathbb{F}}_p$. Điều này có nghĩa là biệt thức của $h/4 = x^3 + ax + c/4$ là $0$. Theo A5, @prop:cgal-cubic-formula, biệt thức này là $-4a^3 - 27(c/4)^2 = -(64a^3 + 27c^2)/16$. Công thức này là một đồng nhất thức với các hệ số nguyên, nên nó đúng trong mỗi đặc số.
:::

::: hint exr:smo-open-diagonal
Trong phần 1, hãy chứng tỏ rằng iđêan của đường chéo có kiểu hữu hạn, và dùng bổ đề Nakayama. Trong phần 2, hãy tìm ra $J = J^2$ bằng một phép nâng.
:::

::: solution exr:smo-open-diagonal
*Một nhận xét.* Cho $i : Z \to O$ là một phép nhúng đóng mà iđêan $\mathcal{I}$ của nó có kiểu hữu hạn, với $\mathcal{I} = \mathcal{I}^2$ gần mỗi điểm của $i(Z)$. Khi đó $i$ là một phép nhúng mở. Thật vậy, cho $z \in i(Z)$. Thớ thặng dư của $\mathcal{I}$ tại $z$ là $\mathcal{I}_z/\mathfrak{m}_z\mathcal{I}_z$, và $\mathcal{I}_z = \mathcal{I}_z^2 \subseteq \mathfrak{m}_z\mathcal{I}_z$. Vậy thớ thặng dư này là $0$. Theo @prop:qcoh-nakayama, $\mathcal{I} = 0$ trên một lân cận mở $V$ của $z$. Vậy $V \subseteq i(Z)$, và $i$ là một đẳng cấu trên $V$. Do đó $i(Z)$ là mở, và $i$ là một đẳng cấu lên lược đồ con mở này.

1. Cho $\Delta$ là một phép nhúng đóng vào lược đồ con mở $O$ của $X \times_S X$, với iđêan $\mathcal{I}$. Tập $\Delta(X)$ được phủ bởi các tập $\operatorname{Spec} B \otimes_A B$, trong đó $B$ được sinh bởi hữu hạn phần tử $b_1, \dots, b_n$ trên $A$. Ở đó iđêan $I$ được sinh bởi tất cả các $\delta(b)$, như trong chứng minh của @prop:smo-diagonal. Công thức cho $\delta(bb')$ chứng tỏ rằng chỉ cần $\delta(b_1), \dots, \delta(b_n)$ là đủ. Vậy $\mathcal{I}$ có kiểu hữu hạn gần $\Delta(X)$. Nếu $f$ không phân nhánh thì $\mathcal{I}/\mathcal{I}^2 = \Omega_{X/S} = 0$, tức là $I = I^2$ trên các tập này. Theo nhận xét trên, $\Delta$ là một phép nhúng mở. Ngược lại, nếu $\Delta$ là một phép nhúng mở thì ta có thể lấy $O = \Delta(X)$ và $\mathcal{I} = 0$. Vậy $\Omega_{X/S} = 0$.
2. Cho $\operatorname{Spec} B \subseteq X$ là một tập mở afin, và cho $\operatorname{Spec} B/J$ là nghịch ảnh của nó trong $Y$. Một cấu xạ étale là trình bày hữu hạn địa phương, nên $J$ hữu hạn sinh (@prop:mph-presentation). Xét hình vuông thử với $T_0 = \operatorname{Spec} B/J$ và $T = \operatorname{Spec} B/J^2$, với ánh xạ đồng nhất $T_0 \to \operatorname{Spec} B/J$ và phép bao hàm $T \to \operatorname{Spec} B$. Theo @thm:smo-lifting, có một phép nâng $T \to Y$ trên $X$. Đó là một đồng cấu của các $B$-đại số $B/J \to B/J^2$. Vậy $J$ tác động như $0$ trên $B/J^2$, và $J = J^2$. Theo nhận xét trên, $i$ là một phép nhúng mở.
:::

::: solution exr:smo-etale-maps
*Trình bày hữu hạn.* Ta có thể lấy $S = \operatorname{Spec} A$, $Y = \operatorname{Spec} B$ và $X = \operatorname{Spec} C$. Cho $b_1, \dots, b_m$ sinh ra $B$ trên $A$, và $c_1, \dots, c_n$ sinh ra $C$ trên $A$. Toàn ánh $A[y_1, \dots, y_m, x_1, \dots, x_n] \to C$ với $y_i \mapsto h^\flat(b_i)$ và $x_j \mapsto c_j$ có hạt nhân hữu hạn sinh (@prop:mph-presentation). Ảnh của các phần tử sinh của nó sinh ra hạt nhân của $B[x_1, \dots, x_n] \to C$. Vậy $h$ trình bày hữu hạn địa phương.

*Phép nâng.* Cho trước một hình vuông thử của $h$: $u : T_0 \to X$ và $v : T \to Y$ với $v|_{T_0} = h \circ u$. Ta hợp thành $v$ với $Y \to S$. Vì $X$ là étale trên $S$ nên có đúng một $S$-cấu xạ $w : T \to X$ với $w|_{T_0} = u$. Ta phải chứng tỏ rằng $h \circ w = v$. Cả hai là các $S$-cấu xạ $T \to Y$ có thu hẹp lên $T_0$ là $h \circ u$. Vì $Y$ không phân nhánh trên $S$ nên chúng bằng nhau. Vậy $w$ là một phép nâng cho $h$. Một phép nâng khác cho $h$ cũng là một phép nâng trên $S$, nên nó là $w$. Theo phần 3 của @thm:smo-lifting, $h$ là étale.

Về $Y$, ta chỉ dùng việc nó không phân nhánh trên $S$.
:::

::: solution exr:smo-not-reduced
Cho $\theta = t^{1/p}$ và $K = k(\theta)$. Đa thức $u^p - t$ là bất khả quy trên $k$ (A5, @ex:sepn-xp-t), nên $k[u]/(u^p - t) = K$.

1. Trên $U$, đặt $u = x/y$. Khi đó $U = \operatorname{Spec} k[u, y, 1/y]/(u^p - t) = \operatorname{Spec} K[y, 1/y]$. Đây là một địa phương hóa của một miền iđêan chính. Vành địa phương tại điểm tổng quát là trường $K(y)$. Tại các điểm khác, nó là vành $K[y]_{(h)}$ với một đa thức monic bất khả quy $h \neq y$, một vành định giá rời rạc. Vậy $U$ là chính quy với số chiều $1$. Tại gốc tọa độ, cho $\mathfrak{m} = (x, y)$ trong vành địa phương của mặt phẳng. Phương trình $x^p - ty^p$ nằm trong $\mathfrak{m}^p \subseteq \mathfrak{m}^2$ và khác $0$. Vậy $X$ không chính quy ở đó (@cor:rlr-hypersurface).
2. Ta có $U \times_k \operatorname{Spec} k' = \operatorname{Spec} k'[u, y, 1/y]/((u - \theta)^p)$. Hàm $u - \theta$ là lũy linh và khác $0$. Vậy lược đồ này không rút gọn. Cả hai đạo hàm của $x^p - ty^p$ là $0$. Vậy $\Omega_{X/k}$ là tự do hạng $2$. Nhưng $X$ là một đường cong trong mặt phẳng, có số chiều $1$. Theo @thm:smo-regular, $X$ không trơn trên $k$ tại điểm nào.
3. Trong mảnh $z = 1$, vành là $k[x, y]/(x^p + sy^p + t)$. Nó là một địa phương hóa của
$$ \mathbb{F}_p[s, t, x, y]/(t + x^p + sy^p) \cong \mathbb{F}_p[s, x, y] , $$
vì ta chỉ làm cho các phần tử khác $0$ của $\mathbb{F}_p[s, t]$ trở nên khả nghịch. Vành đa thức là chính quy (@prop:rlr-polynomial), và các địa phương hóa của nó cũng vậy. Trong mảnh $y = 1$, ta giải $x^p + s + tz^p = 0$ theo $s$ bằng cùng cách. Một điểm nằm ngoài cả hai mảnh có $y = z = 0$, nên $x^p = 0$, và không có điểm nào như vậy. Vậy đường cong là chính quy. Trong mỗi mảnh, cả hai đạo hàm là $0$, nên $\Omega$ có hạng $2$. Số chiều là $1$, và đường cong không trơn trên $k$ tại điểm nào.
:::

::: hint exr:smo-section
Trên các tập afin, lát cắt là một đồng cấu $B \to A$. Với $A \to B \to A$, @eq:smo-second nói gì?
:::

::: solution exr:smo-section
Chọn các tập mở afin $\operatorname{Spec} B \ni x$ trong $X$ và $\operatorname{Spec} A \ni s$ trong $S$ sao cho $B$ là trơn chuẩn trên $A$. Tập $\sigma^{-1}(\operatorname{Spec} B) \cap \operatorname{Spec} A$ là một lân cận mở của $s$, nên nó chứa một $D(a) \ni s$ nào đó với $a \in A$. Thay $A$ bằng $A_a$ và $B$ bằng $B_a$. Bây giờ $\sigma$ gửi $\operatorname{Spec} A$ vào $\operatorname{Spec} B$. Nếu $\sigma(s') \in \operatorname{Spec} B$ thì $s'$ là ảnh của nó trong $\operatorname{Spec} A$. Vậy $\sigma(S) \cap \operatorname{Spec} B$ là lược đồ con đóng của toàn ánh $\sigma^\flat : B \to A$. Gọi $J$ là hạt nhân của nó. Với $B = A[x_1, \dots, x_n]/(f_1, \dots, f_r)$ và $a_i = \sigma^\flat(x_i)$, nó được sinh bởi $x_1 - a_1, \dots, x_n - a_n$.

Ta dùng @eq:smo-second cho $A \to B \to B/J = A$. Ánh xạ cấu trúc $A \to B \to B/J^2$ là một lát cắt của $B/J^2 \to A$. Vậy $\beta$ là đơn ánh, và ảnh của nó là một hạng tử trực tiếp. Vì $\Omega_{A/A} = 0$ nên ánh xạ
$$ \beta : J/J^2 \to A \otimes_B \Omega_{B/A}, \qquad g \mapsto 1 \otimes dg , $$
là một đẳng cấu. Lấy tích tensor với $\kappa(s) = \kappa(x)$. Ta được một đẳng cấu $J \otimes_B \kappa(x) \to \Omega_{X/S} \otimes \kappa(x)$ của các không gian vectơ có số chiều $d$. Chọn $g_1, \dots, g_d \in J$ có các lớp là một cơ sở của $J \otimes_B \kappa(x)$. Theo @prop:qcoh-nakayama, chúng sinh ra $J$ gần $x$. Các vi phân của chúng là một cơ sở của $\Omega_{X/S} \otimes \kappa(x)$, nên theo @thm:smo-etale-local chúng là các tọa độ étale gần $x$. Lấy $U$ là một tập mở mà trên đó cả hai điều này đúng.
:::

::: solution exr:smo-dense
1. Tập này là mở theo @def:smo-smooth. Cho $V \subseteq X$ là một tập mở khác rỗng, và cho $\operatorname{Spec} B \subseteq V$ là afin và khác rỗng. Cho $\eta$ là một iđêan nguyên tố tối tiểu của $B$. Vành địa phương $B_\eta$ có một iđêan nguyên tố duy nhất, và nó là rút gọn, nên iđêan tối đại của nó là $0$. Vậy $\mathcal{O}_{X,\eta}$ là một trường, và $X$ chính quy tại $\eta$. Vì $k$ là hoàn chỉnh nên $X$ trơn tại $\eta$ (@thm:smo-regular). Vậy $V$ chứa một điểm trơn.
2. Lấy $\operatorname{Spec} k[x, y]/(x^p - t)$ với $k = \mathbb{F}_p(t)$. Đây là $\operatorname{Spec} K[y]$ với trường $K = k(t^{1/p})$, nên nó là rút gọn, thậm chí chính quy, với số chiều $1$. Cả hai đạo hàm của $x^p - t$ là $0$, nên $\Omega$ có hạng $2$ tại mỗi điểm. Theo @thm:smo-regular, lược đồ này không trơn trên $k$ tại điểm nào.
:::

::: hint exr:smo-minkowski
Trong phần 1, vành địa phương của $\mathbb{Z}[x_1, \dots, x_n]$ có số chiều $n + 1$, và iđêan tối đại của nó được sinh bởi $p$ và $n$ phương trình. Trong phần 3, hãy xét biệt thức của $K$.
:::

::: solution exr:smo-minkowski
1. Ảnh của một điểm đóng qua một cấu xạ hữu hạn là đóng (@prop:mph-finite-closed), nên $x$ nằm trên một số nguyên tố $p$. Theo @def:smo-smooth, ta có $\mathcal{O}_{X,x} = R/(f_1, \dots, f_n)$, trong đó $R$ là vành địa phương của $P = \mathbb{Z}[x_1, \dots, x_n]$ tại một iđêan tối đại $\mathfrak{n}$ với $p \in \mathfrak{n}$. Vành $R$ là chính quy (@prop:rlr-polynomial). Iđêan $\mathfrak{n}/(p)$ của $\mathbb{F}_p[x_1, \dots, x_n]$ có độ cao $n$ (@prop:rlr-polynomial-local), và $(0) \subset (p)$ là thêm một bước nữa. Vậy $\dim R \ge n + 1$.

   Theo @prop:smo-unramified, iđêan tối đại của $\mathcal{O}_{X,x}$ được sinh bởi $p$. Vậy iđêan tối đại của $R$ được sinh bởi $n + 1$ phần tử $p, f_1, \dots, f_n$. Do đó $\dim R = n + 1$, và các phần tử này là một hệ tham số chính quy. Theo @prop:rlr-quotient, $\mathcal{O}_{X,x}$ là chính quy với số chiều $1$. Vậy nó là một vành định giá rời rạc (@prop:rlr-dimension-one), với iđêan tối đại $(p)$.
2. Vì $f$ là hữu hạn nên $X = \operatorname{Spec} B$, trong đó $B$ là một $\mathbb{Z}$-môđun hữu hạn sinh. Mỗi vành địa phương của $B$ là một địa phương hóa của một vành địa phương tại một điểm đóng. Vậy mọi vành địa phương là miền nguyên. Vì $X$ là liên thông, Noether và khác rỗng nên nó là nguyên, như trong câu hỏi 2 của @chk:smo-regular. Vậy $B$ là một miền nguyên. Theo phần 1, mỗi số nguyên tố $p$ nằm dưới một điểm đóng đều khác $0$ trong $B$. Nếu một số nguyên tố $q$ bằng $0$ trong $B$ thì mọi điểm nằm trên $q$, và đây là một mâu thuẫn. Vậy $\mathbb{Z} \subseteq B$, và trường các phân thức $K$ của $B$ là một mở rộng hữu hạn của $\mathbb{Q}$. Các vành địa phương của $B$ tại các iđêan tối đại là đóng nguyên, nên $B$ là đóng nguyên (@prop:intx-normal-local). Nó cũng nguyên trên $\mathbb{Z}$. Vậy $B = \mathcal{O}_K$. Theo phần 1, không có số nguyên tố $p$ nào phân nhánh trong $K$: các iđêan tối đại của $\mathcal{O}_K$ trên $p$ xuất hiện với số mũ $1$ trong $p\,\mathcal{O}_K$.
3. Đây là phần đến từ lý thuyết số. Định lý Minkowski nói rằng biệt thức $d_K$ của một trường số $K \neq \mathbb{Q}$ thỏa mãn $\lvert d_K\rvert > 1$ [@minkowski1891] (T2, @thm:geon-ramified-prime). Theo định lý Dedekind, mỗi ước nguyên tố của $d_K$ phân nhánh trong $K$ (T2, @thm:ramk-discriminant). Vậy $K = \mathbb{Q}$ và $B = \mathbb{Z}$, và $f$ là một đẳng cấu.
:::
