---
title: "Bài tập"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/exercises.md
source_hash: "6c59b003"
translator: agent
reviewed_by: ""
---

::: exercise exr:ogh-coordinate {level=1}
Chứng tỏ rằng $\mathbb{Z}^n$ với thứ tự theo tọa độ là một l-nhóm, với các phép hội và các phép giao lấy theo từng tọa độ.
:::

::: exercise exr:ogh-lex-total {level=1}
Sắp thứ tự $\mathbb{Z}^n$ theo thứ tự từ điển: $u < v$ khi $u_i < v_i$ với $i$ đầu tiên thỏa mãn $u_i \ne v_i$. Chứng tỏ rằng đây là một thứ tự toàn phần được phép cộng bảo toàn. Chứng tỏ rằng thứ tự này là Archimedes khi và chỉ khi $n = 1$.
:::

::: exercise exr:ogh-inverse {level=1}
Cho $G$ là một nhóm sắp thứ tự bộ phận và $a < b$ trong $G$. Chứng tỏ rằng $b^{-1} < a^{-1}$. Suy ra rằng $g > 1$ khi và chỉ khi $g^{-1} < 1$.
:::

::: exercise exr:ogh-cone-q {level=1}
Hãy tìm nón dương $P$ của $(\mathbb{Q}, +)$ với thứ tự thông thường, và kiểm tra các điều kiện của @prop:ogh-cone. Chứng tỏ rằng $-P$ là nón dương của thứ tự đảo ngược.
:::

::: exercise exr:ogh-roots {level=2}
Cho $G$ là một nhóm sắp thứ tự, $g, h \in G$ và $n \ge 1$ thỏa mãn $g^n = h^n$. Không dùng @prop:ogh-torsion-free, chứng tỏ rằng $g = h$. Suy ra trực tiếp rằng $G$ không có phần tử có cấp hữu hạn nào khác $1$.
:::

::: exercise exr:ogh-chain {level=2}
Chứng tỏ rằng các nhóm con lồi của một nhóm sắp thứ tự tạo thành một xích theo quan hệ bao hàm.
:::

::: exercise exr:ogh-join-identity {level=2}
Cho $G$ là một l-nhóm và $x, y \in G$. Chứng tỏ rằng $(x \wedge y)^{-1} = x^{-1} \vee y^{-1}$ và $x \vee y = y (x \wedge y)^{-1} x$.
:::

::: exercise exr:ogh-parts {level=2}
Cho $G$ là một l-nhóm và $g \in G$. Chứng tỏ rằng $g = g^+ (g^-)^{-1}$ và $g^+ \wedge g^- = 1$.
:::

::: exercise exr:ogh-lex-convex {level=2}
Chứng tỏ rằng các nhóm con lồi của $\mathbb{Z} \times \mathbb{Z}$ với thứ tự từ điển là $\{(0, 0)\}$, $\{0\} \times \mathbb{Z}$ và toàn bộ nhóm.
:::

::: exercise exr:ogh-compute {level=2 compute=true}
Trong $\mathbb{Z} + \mathbb{Z}\sqrt{2}$ với $e = 1$ và $g = \sqrt{2}$, hãy tính $m_n$ với $n \le 50$ chỉ dùng phép tính trên số nguyên. Hãy tìm phân số $m_n/n$ lớn nhất và phân số $(m_n + 1)/n$ nhỏ nhất với $n \le 50$. Làm tròn xuống phân số thứ nhất và làm tròn lên phân số thứ hai tới $4$ chữ số thập phân. Dùng gói `examples/A14/ordered`.
:::

::: exercise exr:ogh-orders-q {level=2}
Chứng tỏ rằng $(\mathbb{Q}, +)$ có đúng hai thứ tự toàn phần được phép cộng bảo toàn.
:::

::: exercise exr:ogh-polynomials {level=2}
Sắp thứ tự $\mathbb{Z}[x]$ bằng cách đặt $p > 0$ khi $p \ne 0$ và hệ số cao nhất của nó là dương. Chứng tỏ rằng điều này làm cho $\mathbb{Z}[x]$ thành một nhóm sắp thứ tự không phải là nhóm Archimedes. Chứng tỏ rằng các lớp Archimedes của nó là các tập gồm các đa thức dương có cùng một bậc.
:::

::: exercise exr:ogh-subgroups-r {level=3}
(1) Chứng tỏ rằng mỗi nhóm con $S$ của $(\mathbb{R}, +)$ hoặc là nhóm cyclic hoặc trù mật trong $\mathbb{R}$.

(2) Cho $G$ là một nhóm sắp thứ tự Archimedes không cyclic, và cho $e > 1$. Chứng tỏ rằng $G$ không có phần tử nhỏ nhất lớn hơn $1$, và rằng $\varphi_e(G)$ trù mật trong $\mathbb{R}$.
:::

::: exercise exr:ogh-rational-functions {level=3}
Trang bị cho $\mathbb{R}(x)$ thứ tự của @ex:ogh-rational-functions. Với $f = p/q \ne 0$, đặt $\deg f = \deg p - \deg q$. Chứng tỏ rằng các nhóm con lồi của $(\mathbb{R}(x), +)$ là $\{0\}$, toàn bộ trường, và các tập $R_k = \{0\} \cup \{ f \ne 0 : \deg f \le k \}$ với $k \in \mathbb{Z}$.
:::

::: exercise exr:ogh-maximal {level=3}
Cho $G$ là một nhóm abel sắp thứ tự, viết theo lối cộng, và cho $C \ne G$ là một nhóm con lồi. Chứng tỏ rằng $G/C$ là nhóm Archimedes khi và chỉ khi không có nhóm con lồi $D$ nào thỏa mãn $C \subsetneq D \subsetneq G$. Dùng @prop:ogh-quotient và các nhóm con $C_g$ của @eq:ogh-cg.
:::

::: exercise exr:ogh-conrad {level=4}
Cho $G$ là một nhóm với một thứ tự toàn phần sao cho $g \le h$ cho $kg \le kh$ với mọi $k$. Giả sử rằng với mọi $g, h > 1$ có một $n \ge 1$ thỏa mãn $g < h^n$. Chứng tỏ rằng $g \le h$ cũng cho $gk \le hk$. Vậy $G$ là một nhóm sắp thứ tự Archimedes, như Conrad đã tìm ra (@sec:ogh-next). Gợi ý: chứng tỏ rằng $g^{-1} h g > 1$ với $h > 1$, trước hết với $g > 1$.
:::

::: exercise exr:ogh-lean {level=2 lean=true}
Trong Lean, chứng minh rằng mỗi trường sắp thứ tự Archimedes có một đồng cấu vành đơn ánh vào $\mathbb{R}$ bảo toàn thứ tự. Với một ánh xạ như thế, `StrictMono f` nói rằng nó là đơn ánh. Bắt đầu từ `Real.nonemptyOrderRingHom`.

```lean
example (K : Type*) [Field K] [LinearOrder K] [IsStrictOrderedRing K] [Archimedean K] :
    ∃ f : K →+*o ℝ, StrictMono f := by
  sorry
```
:::

## Cùng trao đổi

- Chứng minh của @thm:ogh-levi dùng tiên đề chọn hai lần. Với những nhóm nào của chương này, bạn có thể viết ra một thứ tự mà không cần tiên đề chọn?
- Ánh xạ Hölder so sánh $g$ với một đơn vị $e$ chỉ qua các số nguyên. Hãy thảo luận điều này phù hợp với một phép đo bằng thước như thế nào.
- *Dạy lại cho người khác.* Giải thích trên bảng đen vì sao mặt phẳng từ điển không nhúng được vào $\mathbb{R}$. Sau đó giải thích bốn bước của chứng minh @thm:ogh-holder.
- Dự án: Mở rộng gói để tính $\varphi_e(g)$ với $g = a + b\sqrt{2}$ và $e = c + d\sqrt{2}$, chỉ dùng phép tính trên số nguyên. Kiểm tra kết quả với $(a + b\sqrt{2})/(c + d\sqrt{2})$.
