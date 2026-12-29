---
title: "Số vòng quấn"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/05-scir-winding.md
source_hash: "deeaa75b"
translator: agent
reviewed_by: ""
---

Ánh xạ $\mathrm{encode}(\mathrm{base}, -)$ đếm số lần một vòng quay quanh đường tròn. Mục này đặt tên cho nó và nêu các quy tắc của nó. Với các quy tắc đó, ta tính số vòng quấn của một từ theo $\mathrm{loop}$ và $\mathrm{loop}^{-1}$, mỗi lần một chữ cái, như trên cầu thang của @sec:scir-opening.

::: definition def:scir-winding (Số vòng quấn) {lean="none: Lean has no higher inductive types; Mathlib has a winding number for loops in the topological circle, used in the Lean exercise"}
**Số vòng quấn của một vòng** $p : \mathrm{base} = \mathrm{base}$ là
$$ \mathrm{wind}(p) := \mathrm{encode}(\mathrm{base}, p) \equiv \mathrm{transport}^{\mathrm{code}}(p, \mathrm{zero}) : \mathbb{Z} . $$
:::

::: proposition prop:scir-winding (Các quy tắc cho số vòng quấn) {lean="none: Lean has no higher inductive types and no univalence, so this map has no counterpart there"}
Cho $p, q : \mathrm{base} = \mathrm{base}$ và $z : \mathbb{Z}$.

1. $\mathrm{wind}(\mathrm{loop}^z) = z$ và $p = \mathrm{loop}^{\mathrm{wind}(p)}$, nên $\mathrm{wind}$ là một tương đương với nghịch đảo $z \mapsto \mathrm{loop}^z$.
2. $\mathrm{transport}^{\mathrm{code}}(q, z) = z + \mathrm{wind}(q)$.
3. $\mathrm{wind}(\mathrm{refl}) \equiv \mathrm{zero}$ và $\mathrm{wind}(p \bullet q) = \mathrm{wind}(p) + \mathrm{wind}(q)$.
4. Cho $\varepsilon_1, \dots, \varepsilon_m$ là các dấu trong $\{1, -1\}$, và đặt $s_i := \mathrm{succ}$ nếu $\varepsilon_i = 1$ và $s_i := \mathrm{pred}$ nếu $\varepsilon_i = -1$. Khi đó
$$ \mathrm{wind}\bigl(\mathrm{loop}^{\varepsilon_1} \bullet \cdots \bullet \mathrm{loop}^{\varepsilon_m}\bigr) = s_m\bigl(\cdots s_1(\mathrm{zero}) \cdots\bigr) , $$
trong đó phép nối được nhóm từ bên trái, $\mathrm{loop}^{1} := \mathrm{loop}$ và $\mathrm{loop}^{-1}$ là nghịch đảo.

Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$ và tính ngoại diên của hàm.
:::

::: proof
Phần 1. Theo @thm:scir-loops, $\mathrm{wind} \equiv \mathrm{encode}(\mathrm{base}, -)$ là một tương đương với nghịch đảo $z \mapsto \mathrm{loop}^z$. Hai đường đó là hai đồng luân của nghịch đảo này.

Phần 2. Theo phần 1, $q = \mathrm{loop}^{\mathrm{wind}(q)}$. Áp dụng $r \mapsto \mathrm{transport}^{\mathrm{code}}(r, z)$ cho đường này, rồi dùng @lem:scir-transport-powers với $w := \mathrm{wind}(q)$.

Phần 3. Khẳng định thứ nhất là quy tắc tính của phép vận chuyển tại $\mathrm{refl}$. Với khẳng định thứ hai, phần 1 của @prop:pths-transport-laws và phần 2 cho
$$ \mathrm{wind}(p \bullet q) = \mathrm{transport}^{\mathrm{code}}\bigl(q, \mathrm{transport}^{\mathrm{code}}(p, \mathrm{zero})\bigr) = \mathrm{wind}(p) + \mathrm{wind}(q) . $$

Phần 4. Ta dùng quy nạp theo $m$. Với $m = 0$, từ này là $\mathrm{refl}$, và cả hai vế đều là $\mathrm{zero}$. Gọi $r$ là từ gồm $m$ chữ cái đầu tiên. Từ có $m + 1$ chữ cái là $r \bullet \mathrm{loop}^{\varepsilon_{m+1}}$. Với $m = 0$, điều này đúng, chỉ sai khác luật đơn vị. Theo phần 1 của @prop:pths-transport-laws, $\mathrm{wind}(r \bullet \mathrm{loop}^{\varepsilon_{m+1}}) = \mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^{\varepsilon_{m+1}}, \mathrm{wind}(r))$. Đường $\tau$ hoặc $\tau'$ của @eq:scir-tau biến vế phải thành $s_{m+1}(\mathrm{wind}(r))$, và giả thiết quy nạp về $r$ hoàn tất bước này.
:::

Phần 4 chính là chuyến đi trên cầu thang. Bắt đầu ở tầng $\mathrm{zero}$, đi lên một tầng với mỗi chữ cái $\mathrm{loop}$ và đi xuống một tầng với mỗi chữ cái $\mathrm{loop}^{-1}$. Tầng mà chuyến đi kết thúc là số vòng quấn. Theo phần 1, hai từ có cùng số vòng quấn khi và chỉ khi chúng bằng nhau với tư cách là các đường.

::: example ex:scir-word-walk (Một từ có năm chữ cái)
Cho $p := \mathrm{loop}^{-1} \bullet \mathrm{loop}^{-1} \bullet \mathrm{loop} \bullet \mathrm{loop}^{-1} \bullet \mathrm{loop}$. Theo phần 4, chuyến đi qua các tầng
$$ \mathrm{zero}, \ \mathrm{neg}(0), \ \mathrm{neg}(1), \ \mathrm{neg}(0), \ \mathrm{neg}(1), \ \mathrm{neg}(0) . $$
Mỗi bước là một phép tính của $\mathrm{succ}$ hoặc $\mathrm{pred}$ theo @eq:mltt-int-succ, chẳng hạn $\mathrm{succ}(\mathrm{neg}(1)) \equiv \mathrm{neg}(0)$. Vậy $\mathrm{wind}(p) = \mathrm{neg}(0)$, tức là số nguyên $-1$, và $p = \mathrm{loop}^{-1}$ theo phần 1. @fig:scir-words vẽ chuyến đi này bên cạnh chuyến đi của phần mở đầu.
:::

::: figure fig:scir-words {fig=f11-scir-words width=0.9}
Hai chuyến đi trên các tầng. Trục ngang đếm các chữ cái của một từ, và trục đứng là số tầng. Bên trái, từ của @ex:scir-word-walk kết thúc ở tầng $-1$. Bên phải, từ $\mathrm{loop}^3 \bullet \mathrm{loop}^{-5} \bullet \mathrm{loop}$ của @sec:scir-opening cũng kết thúc ở tầng $-1$.
:::

Trong lý thuyết này, mỗi bước của chuyến đi là một đường, không phải là một phán đoán. Tiên đề đơn trị không có quy tắc tính, nên hạng thức $\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}, \mathrm{zero})$ không rút gọn về $\mathrm{pos}(0)$. Ta chỉ có đường $\tau(\mathrm{zero})$. Bản thân các số nguyên $\mathrm{succ}(\mathrm{zero})$ và $\mathrm{pos}(0)$ thì trùng nhau theo phán đoán, nên phần số học của phần 4 tính ra được. Trong lý thuyết kiểu lập phương, các quy tắc tính cũng đúng theo phán đoán với các hàm tạo đường, và phép vận chuyển dọc theo một đường của vũ trụ tính ra được [@coquandhubermortberg2018; @vezzosimortbergabel2021]. Ta chỉ phát biểu điều này và không dùng nó.

::: pitfall pit:scir-wind-classes (Một số cho mỗi đường, không phải cho mỗi lớp)
Tôpô cổ điển cho mỗi lớp đồng luân của các vòng một số vòng quấn, rồi chứng minh rằng số này được xác định tốt. Ở đây $\mathrm{wind}$ được định nghĩa trên các đường, và không có thương nào xuất hiện. Lý do là @cor:scir-circle-groups: kiểu $\mathrm{base} = \mathrm{base}$ đã là một tập hợp, nên một đường và lớp của nó mang cùng một thông tin. Hãy lấy một kiểu mà kiểu vòng của nó không phải là một tập hợp. Một ánh xạ từ các vòng của kiểu đó tới $\mathbb{Z}$ vẫn phân tích qua phép chặt cụt tập hợp theo @prop:trnc-universal, vì $\mathbb{Z}$ là một tập hợp.
:::

Chương trình trong `examples/F11/winding` làm theo phần 4. Nó đọc một từ dưới dạng một danh sách các số mũ và đi trên các tầng. Với các từ theo nhiều vòng, nó cũng tính các từ rút gọn và tác động của một họ hoán vị, những thứ mà @sec:scir-bouquet dùng đến. @exr:scir-random-words so sánh các số vòng quấn của nó với tổng góc quay của một đường vẽ trong mặt phẳng.

::: check chk:scir-winding

1. Tính $\mathrm{wind}(\mathrm{loop} \bullet \mathrm{loop}^{-1} \bullet \mathrm{loop}^{-1})$ bằng phần 4.
2. Vì sao $\mathrm{wind}(p^{-1})$ là số đối của $\mathrm{wind}(p)$? Dùng phần 3 và $p \bullet p^{-1} = \mathrm{refl}$.
3. $\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}, \mathrm{zero}) \equiv \mathrm{pos}(0)$ có đúng theo phán đoán trong lý thuyết này không?
:::
