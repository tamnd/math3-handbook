---
title: "Bài tập"
source: content/F10-topos-theory/08-lawvere-tierney/exercises.md
source_hash: "ebd1e058"
translator: agent
reviewed_by: ""
---

::: exercise exr:lawt-implies {level=1}
Cho $u$ là một vật con của $1$. Chỉ ra rằng $A \mapsto (u_X \Rightarrow A)$ là một toán tử bao đóng phổ dụng, và do đó $u \Rightarrow {-}$ là một toán tử.
:::

::: exercise exr:lawt-or-empty {level=1}
Với toán tử $u \vee {-}$, hãy tìm bao đóng của $0$ trong $X$. Khi nào thì $0$ đóng trong $X$?
:::

::: exercise exr:lawt-two-values {level=1}
Trong $\mathsf{Set}$, $\Omega = \{0, 1\}$. Hãy tìm mọi ánh xạ $j \colon \Omega \to \Omega$ thỏa mãn ba quy tắc, và gọi tên topos con của mỗi ánh xạ.
:::

::: exercise exr:lawt-dense-graphs {level=1}
Với $\neg\neg$ trên các đồ thị, chỉ ra rằng một đồ thị con $A$ của $X$ là trù mật khi và chỉ khi nó chứa mọi đỉnh của $X$.
:::

::: exercise exr:lawt-implication {level=2}
Với một toán tử $j$ và các vật con $A, B$ của $X$, chỉ ra rằng $\overline{A \Rightarrow B} \le (\overline{A} \Rightarrow \overline{B})$. Với $u \vee {-}$ trên $\mathsf{Sh}(\mathbb{R})$ và $u = (0, \infty)$, hãy tìm $A$ và $B$ mà tại đó hai vế khác nhau.
:::

::: exercise exr:lawt-closed-union {level=2}
Chỉ ra rằng giao của hai vật con đóng là đóng. Với $\neg\neg$ trên $\mathsf{Sh}(\mathbb{R})$, chỉ ra rằng $(0, 1)$ và $(1, 2)$ đóng trong $1$ nhưng hợp của chúng thì không.
:::

::: exercise exr:lawt-separated-graph {level=2}
Hãy mô tả các đồ thị tách đối với $\neg\neg$. Hãy cho một đồ thị tách không phải là bó, và tính bó liên kết của nó.
:::

::: exercise exr:lawt-omega-graphs {level=2}
Hãy tính $\Omega_{\neg\neg}$ cho các đồ thị như một đồ thị. Kiểm tra rằng nó là đồ thị đầy đủ trên hai đỉnh, phù hợp với $\Omega = \{0, 1\}$ của $\mathsf{Set}$.
:::

::: exercise exr:lawt-boolean {level=2}
Cho $j \ge \neg\neg$. Chỉ ra rằng mỗi vật con đóng đối với $j$ là đóng đối với $\neg\neg$, và rằng $\mathsf{Sh}_j(\mathcal{E})$ là Boole.
:::

::: exercise exr:lawt-point {level=2}
Cho $x$ là một điểm của một không gian $X$, với điểm thớ $p \colon \mathsf{Set} \to \mathsf{Sh}(X)$. Chỉ ra rằng bao đóng của một tập mở $U$ trong $1$ đối với toán tử của $p$ là $X$ nếu $x \in U$, và là $X \setminus \overline{\{x\}}$ nếu $x \notin U$. Nếu $\{x\}$ là đóng, hãy chỉ ra rằng đây là bao đóng đối với $u \vee {-}$ với $u = X \setminus \{x\}$.
:::

::: exercise exr:lawt-discrete {level=2}
Cho $X$ là một không gian, và cho $X_d$ là tập của nó với tôpô rời rạc. Chỉ ra rằng ánh xạ đồng nhất $X_d \to X$ cho một phép toàn ánh hình học $\mathsf{Sh}(X_d) \to \mathsf{Sh}(X)$.
:::

::: exercise exr:lawt-constant {level=2}
Cho $\mathcal{E}$ là một topos Grothendieck không tầm thường, với $\gamma \colon \mathcal{E} \to \mathsf{Set}$ và $\gamma^\ast S = \coprod_S 1$. Chỉ ra rằng $\gamma^\ast$ là trung thành, và do đó $\gamma$ là một phép toàn ánh.
:::

::: exercise exr:lawt-set-operators {level=2}
Cho $I$ là một tập, xem như một phạm trù rời rạc. Chỉ ra rằng các toán tử trên $\mathsf{PSh}(I) \simeq \mathsf{Set}^I$ tương ứng với các tập con của $I$, và mô tả mỗi topos con.
:::

::: exercise exr:lawt-join {level=3}
Cho $\mathcal{C}$ là một phạm trù nhỏ. Chỉ ra rằng mỗi giao của các tôpô trên $\mathcal{C}$ là một tôpô, và do đó hai tôpô $J$ và $K$ có một hợp $J \vee K$. Chỉ ra rằng một tiền bó là một $(J \vee K)$-bó khi và chỉ khi nó là một $J$-bó và là một $K$-bó.
:::

::: exercise exr:lawt-glue {level=3}
Cho $u$ là một vật con của $1$. Cho $\mathbf{o}$ và $\mathbf{c}$ là các hàm tử bó liên kết đối với $u \Rightarrow {-}$ và $u \vee {-}$, với các đơn vị $\eta^{\mathbf{o}}$ và $\eta^{\mathbf{c}}$.

1. Chỉ ra rằng mỗi vật con $A$ của $X$ là giao của hai bao đóng của nó. Hãy tính cả hai bao đóng với $X = 1$ trong $\mathsf{Sh}(\mathbb{R})$, $u = (0, \infty)$ và $A = (-1, 1)$.
2. Cho $g \colon X \to Y$ là một ánh xạ sao cho $\mathbf{o} g$ và $\mathbf{c} g$ là các đẳng cấu. Chỉ ra rằng $g$ là một đẳng cấu.
3. Chỉ ra rằng $X$ là tích thớ của $\eta^{\mathbf{c}}_{\mathbf{o} X} \colon \mathbf{o} X \to \mathbf{c} \mathbf{o} X$ và $\mathbf{c} \eta^{\mathbf{o}}_X \colon \mathbf{c} X \to \mathbf{c} \mathbf{o} X$, với các phép chiếu $\eta^{\mathbf{o}}_X$ và $\eta^{\mathbf{c}}_X$.
:::

::: exercise exr:lawt-no-map {level=3}
Cho $B$ là các tập mở chính quy của $\mathbb{R}$. Chỉ ra rằng $\mathsf{Sh}_{\neg\neg}(\mathsf{Sh}(\mathbb{R})) \simeq \mathsf{Sh}(B)$, và dùng @prop:gmor-no-points để chỉ ra một lần nữa rằng nó không có điểm nào.
:::

::: exercise exr:lawt-orthogonal {level=4}
Cho $s \colon \mathcal{F} \to \mathcal{G}$ là một phép toàn ánh và $e \colon \mathcal{H} \to \mathcal{E}$ là một phép nhúng, và cho $a \colon \mathcal{F} \to \mathcal{H}$ và $b \colon \mathcal{G} \to \mathcal{E}$ thỏa mãn $e a \cong b s$. Chỉ ra rằng có $d \colon \mathcal{G} \to \mathcal{H}$ với $d s \cong a$ và $e d \cong b$. Các bước: (a) chỉ ra rằng $j_{bs} = j_b$; (b) chỉ ra rằng $j_e \le j_{ea}$; (c) suy ra rằng $b_\ast$ nhận giá trị trong các $j_e$-bó, và định nghĩa $d$.
:::

::: exercise exr:lawt-lean {level=2 lean=true}
Trong Lean với Mathlib, một `Nucleus` là một ánh xạ $j$ bảo toàn các giao hai phần tử, lũy đẳng, và có $a \le j a$ với mỗi $a$. Bên trong một topos, quy tắc cuối cùng suy ra từ ba quy tắc của @def:lawt-topology, vì ba quy tắc này đúng tại mọi giai đoạn. Với một đại số Heyting riêng lẻ, ta phải yêu cầu nó. Hãy chứng minh rằng $a \mapsto \neg\neg a$ là một `Nucleus` trên mỗi đại số Heyting. Các điểm bất động của nó là `Heyting.Regular`.
:::
