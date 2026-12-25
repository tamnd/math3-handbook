---
title: "Bài tập"
source: content/G13-schemes/08-quasi-coherent-sheaves/exercises.md
source_hash: "009ce39b"
translator: agent
reviewed_by: ""
---

::: exercise exr:qcoh-z60 {level=1}
Tìm hạng của bó của $\mathbb{Z}/60$ tại mọi điểm của $\operatorname{Spec}\mathbb{Z}$. Sau đó tìm mọi nhóm abel có $60$ phần tử mà bó của nó có hạng $2$ tại $(2)$. Một nhóm abel hữu hạn có được xác định bởi số phần tử của nó và bởi các hạng của bó tương ứng không?
:::

::: exercise exr:qcoh-cubics {level=1}
Hãy đưa ra một cơ sở của các lát cắt của $\mathcal{O}(3)$ trên $\mathbb{P}^2_{\mathbb{Z}}$. Với một trường $k$, tìm số chiều của không gian các lát cắt của $\mathcal{O}(3)$ trên $\mathbb{P}^2_k$ triệt tiêu tại $(1 : 0 : 0)$.
:::

::: exercise exr:qcoh-cross-support {level=1}
Cho $A = k[x, y]$, $M = A/(xy)$ và $N = A/(x) \oplus A/(y)$. Tìm các giá và các linh hóa tử của $\widetilde{M}$ và $\widetilde{N}$, và tìm các hạng tại mọi điểm. Hai bó này có đẳng cấu không?
:::

::: exercise exr:qcoh-pullback-z12 {level=1}
Cho $\mathcal{F}$ là bó của $\mathbb{Z}/12$ trên $\operatorname{Spec}\mathbb{Z}$. Tìm các kéo lùi của nó lên $\operatorname{Spec}\mathbb{F}_2$, $\operatorname{Spec}\mathbb{Z}/4$, $\operatorname{Spec}\mathbb{Z}[1/2]$ và $\operatorname{Spec}\mathbb{Q}$.
:::

::: exercise exr:qcoh-zero-fibres {level=2}
1. Cho $M$ là một $A$-môđun hữu hạn sinh. Chứng tỏ rằng $\widetilde{M} = 0$ đúng khi mọi thớ thặng dư của $\widetilde{M}$ là $0$.
2. Chứng tỏ rằng mọi thớ thặng dư của bó của $\mathbb{Z}$-môđun $\mathbb{Q}/\mathbb{Z}$ là $0$.
:::

::: exercise exr:qcoh-twists {level=2}
Cho $A \ne 0$ là một vành, và cho $\mathcal{O}(d)$ và $\mathcal{O}(e)$ là các bó trên $\mathbb{P}^n_A$ với $n \ge 1$.

1. Chứng tỏ rằng $\mathcal{H}om(\mathcal{O}(d), \mathcal{O}(e)) \cong \mathcal{O}(e - d)$.
2. Chứng tỏ rằng $\mathcal{O}(d) \cong \mathcal{O}(e)$ chỉ với $d = e$.
3. Với những $d$ và $e$ nào thì ánh xạ $\Gamma(\mathcal{O}(d)) \otimes_A \Gamma(\mathcal{O}(e)) \to \Gamma(\mathcal{O}(d + e))$ là toàn ánh?
:::

::: exercise exr:qcoh-square-map {level=2}
Cho $k$ là một trường và $f : \mathbb{A}^1_k \to \mathbb{A}^1_k$ là cấu xạ $x \mapsto x^2$. Gọi $t$ là tọa độ của đích.

1. Chứng tỏ rằng $f_\ast\mathcal{O}$ là tự do hạng $2$. Tìm ma trận của phép nhân với $x$ trên nó.
2. Tìm ảnh trực tiếp của các bó chọc trời tại các điểm $x = 0$ và $x = 1$.
3. Cho $\mathcal{F}$ là tự do địa phương hạng $r$ trên nguồn. Chứng tỏ rằng $f_\ast\mathcal{F}$ là tự do địa phương hạng $2r$.
:::

::: exercise exr:qcoh-extension-by-zero {level=2}
Cho $X = \mathbb{A}^1_k$ và cho $U$ là một tập mở của $X$ với $U \ne \varnothing$ và $U \ne X$. Với $V$ mở, đặt $\mathcal{J}(V) = \mathcal{O}_X(V)$ nếu $V \subseteq U$, và $\mathcal{J}(V) = 0$ nếu không.

1. Chứng tỏ rằng $\mathcal{J}$ là một bó iđêan, và tìm các thớ của bó này.
2. Chứng tỏ rằng $\mathcal{J}$ không tựa mạch lạc.
3. Chứng tỏ rằng $\mathcal{J} \subseteq \mathcal{I}_Z$ với mỗi lược đồ con đóng $Z$ có tập điểm là $X \setminus U$.
:::

::: exercise exr:qcoh-onto-iso {level=2}
1. Cho $\varphi : \mathcal{E} \to \mathcal{F}$ là một cấu xạ toàn ánh giữa các bó tự do địa phương có cùng hạng hữu hạn $r$ trên một lược đồ. Chứng tỏ rằng $\varphi$ là một đẳng cấu.
2. Chứng tỏ rằng điều này sai nếu thay “toàn ánh” bằng “đơn ánh”, và cũng sai với các bó tự do có hạng vô hạn.
:::

::: exercise exr:qcoh-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean rằng bó của một tổng trực tiếp $M \oplus N$ của hai $R$-môđun là tổng trực tiếp của hai bó.
:::

::: lean exr:qcoh-lean
:::

::: exercise exr:qcoh-random-strata {level=2 compute=true}
Lấy một ma trận với $n$ hàng và $m$ cột mà các phần tử là $a + bx + cy$ với $a, b, c \in \mathbb{F}_p$.

1. Xét tất cả $p^{3mn}$ ma trận như vậy. Chứng tỏ rằng số trung bình các điểm trong $\mathbb{F}_p^2$ mà tại đó đối hạt nhân có hạng $r$ là $p^2 N_{n - r}/p^{mn}$. Ở đây $N_s$ là số các ma trận hạng $s$ trên $\mathbb{F}_p$ với $n$ hàng và $m$ cột.
2. Tính các trung bình này với $n = m = 2$ và $p = 3, 5, 7$.
3. Viết một chương trình lấy $2000$ ma trận ngẫu nhiên thuộc loại này, tìm các tầng bằng @alg:qcoh-rank, và so sánh các trung bình.
:::

::: exercise exr:qcoh-hom {level=3}
Cho $\mathcal{F}$ và $\mathcal{G}$ là các bó tựa mạch lạc trên một lược đồ $X$.

1. Cho $\mathcal{F}$ là trình bày hữu hạn. Chứng tỏ rằng $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ là tựa mạch lạc.
2. Cho $X$ là Noether địa phương, và $\mathcal{F}$ và $\mathcal{G}$ là mạch lạc. Chứng tỏ rằng $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ là mạch lạc.
3. Cho $X = \operatorname{Spec}\mathbb{Z}$ và $\mathcal{F} = \mathcal{O}_X^{(\mathbb{N})}$. Chứng tỏ rằng $\mathcal{H}om(\mathcal{F}, \mathcal{O}_X)$ không tựa mạch lạc.
:::

::: exercise exr:qcoh-projection-formula {level=3}
Cho $f : X \to Y$ là một cấu xạ của các không gian vành, $\mathcal{F}$ là một $\mathcal{O}_X$-môđun, và $\mathcal{E}$ là một bó tự do địa phương có hạng hữu hạn trên $Y$.

1. Dựng một cấu xạ $f_\ast\mathcal{F} \otimes \mathcal{E} \to f_\ast(\mathcal{F} \otimes f^\ast\mathcal{E})$, và chứng tỏ rằng nó là một đẳng cấu.
2. Cho $f : \mathbb{P}^n_A \to \operatorname{Spec} A$. Tìm $\Gamma(\mathbb{P}^n_A, f^\ast\widetilde{P})$ với một $A$-môđun tự do hữu hạn sinh $P$.
3. Cho $f$ là phép bao hàm của mặt phẳng bỏ đi gốc tọa độ vào mặt phẳng. Chứng tỏ rằng phần 1 sai với $\mathcal{F} = \mathcal{O}$ và bó chọc trời $\mathcal{E} = \kappa(0)$ của gốc tọa độ.
:::

::: exercise exr:qcoh-infinite-union {level=3}
Cho $X$ là hợp rời của các lược đồ $X_n = \operatorname{Spec}\mathbb{Z}$ với $n \in \mathbb{N}$, và $f : X \to \operatorname{Spec}\mathbb{Z}$ là cấu xạ mà trên mỗi $X_n$ là đồng nhất.

1. Chứng tỏ rằng $f_\ast\mathcal{O}_X$ không tựa mạch lạc.
2. Giả thiết nào của @thm:qcoh-direct-image không đúng, và giả thiết nào đúng?
3. Cho $\mathcal{F}$ là bó trên $X$ mà trên mỗi $X_n$ liên kết với $\mathbb{Z}/2$. Bó $f_\ast\mathcal{F}$ có tựa mạch lạc không?
:::

::: exercise exr:qcoh-large-degrees {level=3}
Cho $A$ là một vành, $S = A[x_0, \dots, x_n]$, và $M$ là một $S$-môđun phân bậc. Với $e \in \mathbb{Z}$, đặt $M_{\ge e} = \bigoplus_{d \ge e} M_d$.

1. Chứng tỏ rằng $M_{\ge e}$ là một môđun con, và nó cho cùng một bó trên $\mathbb{P}^n_A$ như $M$.
2. Cho $M$ là hữu hạn sinh. Chứng tỏ rằng $\widetilde{M} = 0$ đúng khi $M_d = 0$ với mọi $d$ đủ lớn.
3. Tìm hai iđêan thuần nhất khác nhau của $k[x_0, x_1]$ cho cùng một lược đồ con đóng có một điểm. Cũng chứng tỏ rằng phần 2 sai nếu bỏ “hữu hạn sinh”.
:::

::: exercise exr:qcoh-many-extensions {level=3}
Cho $X = \mathbb{A}^2_k$ và $U$ là mặt phẳng bỏ đi gốc tọa độ.

1. Chứng tỏ rằng bó $\mathcal{O}_U$ có vô hạn cách mở rộng thành các bó mạch lạc trên $X$, trong đó không có hai bó nào đẳng cấu với nhau.
2. Cho $\mathcal{E}$ là tự do địa phương có hạng hữu hạn trên $X$, với phép bao hàm $j : U \to X$. Chứng tỏ rằng $\mathcal{E} \cong j_\ast(\mathcal{E}|_U)$. Suy ra rằng một bó trên $U$ có nhiều nhất một cách mở rộng thành một bó tự do địa phương có hạng hữu hạn.
:::

::: exercise exr:qcoh-curve-splitting {level=3}
Cho $X$ là một lược đồ nguyên, chuẩn tắc, Noether có số chiều $1$, và $\mathcal{F}$ là một bó mạch lạc trên $X$.

1. Chứng tỏ rằng các phần tử xoắn của các môđun $\Gamma(U, \mathcal{F})$, với $U$ afin, tạo thành một môđun con mạch lạc $\mathcal{T}$, và $\mathcal{F}/\mathcal{T}$ là tự do địa phương.
2. Chứng tỏ rằng $\mathcal{T}$ là một tổng trực tiếp hữu hạn của các bó $i_{z\ast}T_z$ tại các điểm đóng $z$. Ở đây $T_z = \mathcal{T}_z$, và $i_z : \{z\} \to X$ là phép bao hàm.
3. Chứng tỏ rằng $\mathcal{F} \cong \mathcal{T} \oplus \mathcal{F}/\mathcal{T}$.
4. Chứng tỏ rằng khẳng định cuối cùng của phần 1 sai với điểm lùi $\operatorname{Spec} k[t^2, t^3]$.
:::

::: exercise exr:qcoh-line-bundles-sum {level=4 source=hazewinkelmartin1982}
Cho $k$ là một trường và $\mathcal{E}$ là tự do địa phương hạng $r$ trên $\mathbb{P}^1_k$. Chứng tỏ rằng $\mathcal{E} \cong \mathcal{O}(m_1) \oplus \dots \oplus \mathcal{O}(m_r)$, và các $m_i$ là duy nhất sai khác thứ tự của chúng. Đặt $t = x_1/x_0$, $s = 1/t$, $M_0 = \Gamma(U_0, \mathcal{E})$ và $M_1 = \Gamma(U_1, \mathcal{E})$. Cả hai đều là các môđun con của $L = \Gamma(U_0 \cap U_1, \mathcal{E})$.

1. Chứng tỏ rằng $M_0$ là tự do trên $k[t]$ và $M_1$ là tự do trên $k[s]$, cả hai đều có hạng $r$.
2. Với $e \in M_0$, $e \ne 0$, chứng tỏ rằng có một số nguyên nhỏ nhất $\delta(e)$ với $s^{\delta(e)}e \in M_1$.
3. Chứng tỏ rằng có một cơ sở $e_1, \dots, e_r$ của $M_0$ mà với nó tổng của các $d_i = \delta(e_i)$ là nhỏ nhất có thể. Hãy dùng định thức của ma trận viết các $e_i$ theo một cơ sở của $M_1$.
4. Chứng tỏ rằng với một cơ sở như vậy, các phần tử $s^{d_i}e_i$ độc lập tuyến tính trong $M_1/sM_1$. Suy ra rằng chúng là một cơ sở của $M_1$.
5. Hoàn thành chứng minh. Với tính duy nhất, hãy dùng các số chiều của $\Gamma(\mathbb{P}^1_k, \mathcal{E}(j))$ với mọi $j$.
:::

## Cùng trao đổi

1. “Một môđun là một họ các không gian vectơ trên một không gian.” Điều gì đúng trong câu này, và họ các thớ thặng dư quên điều gì? Hãy dùng $\mathbb{Z}/4$ và $k[\varepsilon]/(\varepsilon)$.
2. Trên một lược đồ afin, các lát cắt toàn cục cho biết toàn bộ bó. Trên $\mathbb{P}^n$ thì không. Hãy giải thích cho một người bạn các phép xoắn khắc phục điều này như thế nào.
3. Những chứng minh nào của chương này dùng việc hữu hạn tập mở là đủ? Điều gì hỏng khi có vô hạn tập mở?

Dự án: lấy ma trận của @ex:qcoh-strata trên $\mathbb{F}_p$ với mọi số nguyên tố $p < 50$. Đếm các điểm trong mỗi tầng, đoán các công thức phụ thuộc vào $p$ modulo $3$, và chứng minh chúng. Sau đó chọn ma trận các dạng tuyến tính của riêng bạn, và so sánh hình vẽ với đường cong $\det\Phi = 0$.
