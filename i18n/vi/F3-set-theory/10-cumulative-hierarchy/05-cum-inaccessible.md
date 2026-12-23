---
title: Bản số không đạt tới được
source: content/F3-set-theory/10-cumulative-hierarchy/05-cum-inaccessible.md
source_hash: "6d8ddf1f"
translator: agent
reviewed_by: ""
---

Tầng $V_{\omega + \omega}$ không thỏa tiên đề thay thế vì một tập có lực lượng $\aleph_0$ có một ảnh leo vượt qua tầng đó. Một tầng $V_\kappa$ đóng với tiên đề thay thế khi các tập trong nó nhỏ và $\kappa$ không thể đạt tới bằng ít hơn $\kappa$ bước. Các bản số có những tính chất này là các bản số không đạt tới được.

::: definition def:cum-inaccessible (Bản số không đạt tới được)
Một bản số $\kappa$ là một **bản số không đạt tới được** nếu nó không đếm được, chính quy (@def:cof-regular) và là một bản số giới hạn mạnh (@def:cof-strong-limit): $2^\mu < \kappa$ với mỗi bản số $\mu < \kappa$.
:::

::: lean def:cum-inaccessible
:::

Bản số $\aleph_0$ chính quy và là một bản số giới hạn mạnh, nhưng nó đếm được; định nghĩa đòi hỏi nhiều hơn. Dưới giả thuyết continuum suy rộng, $2^\mu = \mu^+$ với mỗi $\mu$ vô hạn, nên mọi bản số giới hạn đều là giới hạn mạnh. Không có giả thuyết đó, một bản số không đếm được, chính quy và là một bản số giới hạn, nhưng có thể không phải giới hạn mạnh, được gọi là *không đạt tới được yếu*.

*Các tầng dưới một bản số không đạt tới được thì nhỏ.* Cho $\kappa$ không đạt tới được. Ta chứng minh rằng $|V_\alpha| < \kappa$ với mỗi $\alpha < \kappa$, bằng quy nạp theo $\alpha$. Với $\alpha = 0$, tầng đó rỗng. Nếu $|V_\alpha| = \mu < \kappa$ thì $|V_{\alpha + 1}| = 2^\mu < \kappa$, vì $\kappa$ là một bản số giới hạn mạnh. Nếu $\alpha < \kappa$ là một số thứ tự giới hạn thì $V_\alpha$ là một hợp của $|\alpha| < \kappa$ tập, mỗi tập có lực lượng nhỏ hơn $\kappa$. Các lực lượng đó có một cận trên nhỏ nhất dưới $\kappa$ (@lem:cof-bounded), nên hợp có lực lượng nhỏ hơn $\kappa$ theo @thm:crd-union-bound. Mỗi $x \in V_\kappa$ nằm trong một $V_\alpha$ nào đó với $\alpha < \kappa$, nên $x \subseteq V_\alpha$ và $|x| < \kappa$. Cuối cùng, $V_\kappa$ là một hợp của $\kappa$ tập có lực lượng nhỏ hơn $\kappa$, và nó chứa $\kappa$, nên $|V_\kappa| = \kappa$.

::: theorem thm:cum-inaccessible-model (Các mô hình của Zermelo)
Nếu $\kappa$ là một bản số không đạt tới được thì $V_\kappa$ là một mô hình của ZFC.
:::

::: proof
Vì $\kappa$ là một số thứ tự giới hạn lớn hơn $\omega$, @prop:cum-zermelo-model cho mọi tiên đề trừ tiên đề thay thế. Cho $x \in V_\kappa$, và cho $F$ là một hàm từ $x$ vào $V_\kappa$ được một công thức định nghĩa trong $V_\kappa$. Ảnh của $F$ là một tập theo tiên đề thay thế trong $V$, và ta chứng minh rằng nó thuộc $V_\kappa$. Với mỗi $y \in x$, đặt $\alpha_y = \operatorname{rank}(F(y)) < \kappa$. Như ta đã chứng minh ở trên, $|x| < \kappa$. Một tập gồm ít hơn $\kappa$ số thứ tự nhỏ hơn $\kappa$ thì bị chặn dưới $\kappa$, vì $\kappa$ chính quy (@lem:cof-bounded). Vậy có $\beta < \kappa$ với $\alpha_y < \beta$ với mỗi $y \in x$. Khi đó ảnh của $F$ là một tập con của $V_\beta$, và nó là một phần tử của $V_{\beta + 1} \subseteq V_\kappa$.
:::

@fig:cum-inaccessible cho bức tranh. Dưới $\kappa$, vũ trụ là một bản sao nhỏ của toàn thể: một mô hình của ZFC là một tập. Điều này có một cái giá.

::: figure fig:cum-inaccessible {fig=f3-cum-inaccessible width=0.75}
Vũ trụ bị cắt tại một bản số không đạt tới được $\kappa$. Phần $V_\kappa$, được tô màu, là một mô hình của ZFC. Mỗi tầng $V_\alpha$ với $\alpha < \kappa$ có ít hơn $\kappa$ phần tử, nên không tập nào của $V_\kappa$ chạm tới mức $\kappa$.
:::

*ZFC không chứng minh được rằng bản số không đạt tới được tồn tại, nếu ZFC phi mâu thuẫn.* Giả sử ZFC chứng minh được rằng một bản số không đạt tới được $\kappa$ tồn tại. Khi đó ZFC chứng minh được rằng tập $V_\kappa$ là một mô hình của ZFC, theo @thm:cum-inaccessible-model. Một lý thuyết có mô hình thì phi mâu thuẫn, và ZFC cũng chứng minh được sự kiện này. Vậy ZFC chứng minh được tính phi mâu thuẫn của chính nó. Theo định lý bất toàn thứ hai của Gödel (@thm:inc-second), khi đó ZFC mâu thuẫn. Vậy một ZFC phi mâu thuẫn không chứng minh được rằng bản số không đạt tới được tồn tại.

Phát biểu rằng không có bản số không đạt tới được nào cũng phi mâu thuẫn với ZFC, nếu ZFC phi mâu thuẫn. Nếu một mô hình của ZFC không có bản số không đạt tới được thì ta xong. Nếu không, đặt $\kappa$ là bản số không đạt tới được nhỏ nhất của nó. Khi đó $V_\kappa$ chứa mọi tập con của các phần tử của nó, nên nó tính đúng các tập lũy thừa và các độ đồng cuối dưới $\kappa$. Vậy $V_\kappa$ là một mô hình của ZFC trong đó không bản số nào không đạt tới được. Phát biểu “có một bản số không đạt tới được” là tiên đề đầu tiên trong các tiên đề về *bản số lớn*, mà F9 gặp lại trong các mô hình của ZFC.

::: check chk:cum-inaccessible
1. Vì sao $\aleph_\omega$ không phải là bản số không đạt tới được? Vì sao $\aleph_1$ không phải là bản số không đạt tới được?
2. Nếu $\kappa$ không đạt tới được thì $\mathbb{R}$ có phải là một phần tử của $V_\kappa$ không? $V_{\omega + \omega}$ thì sao?
3. Chứng minh của @thm:cum-inaccessible-model dùng việc $\kappa$ chính quy ở đâu? Nó dùng việc $\kappa$ là một bản số giới hạn mạnh ở đâu?
:::
