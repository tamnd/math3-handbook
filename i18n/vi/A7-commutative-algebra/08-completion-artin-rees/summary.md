---
title: "Tóm tắt"
source: content/A7-commutative-algebra/08-completion-artin-rees/summary.md
source_hash: "ffbab6c8"
translator: agent
reviewed_by: ""
---

- Các môđun con $I^nM$ là các lân cận của $0$ trong tôpô $I$-adic của $M$. Tôpô này là Hausdorff khi và chỉ khi $\bigcap I^nM = 0$. Mọi bộ lọc ổn định theo $I$ đều cho tôpô này, và chúng khác nhau bởi một độ dịch bị chặn (@prop:acmp-same-topology).
- Đầy đủ hóa $\hat{M} = \varprojlim M/I^nM$ gồm các dãy tương thích. Đầy đủ hóa của $k[x]$ theo $(x)$ là $k[[x]]$ (@prop:acmp-power-series), và đầy đủ hóa của $\mathbb{Z}$ theo $(p)$ là $\mathbb{Z}_p$.
- Nếu $I$ hữu hạn sinh, thì $\hat{M}$ đầy đủ và $\hat{M}/I^n\hat{M} \cong M/I^nM$ (@prop:acmp-complete). Đầy đủ hóa theo một iđêan tối đại là một vành địa phương có cùng trường thặng dư (@prop:acmp-local).
- Trên một vành Noether, đại số Rees là Noether (@prop:acmp-rees-noetherian). Vậy với $N \subseteq M$ và $M$ hữu hạn sinh, $N \cap I^nM = I^{n-c}(N \cap I^cM)$ với mọi $n \ge c$ (@thm:acmp-artin-rees).
- Phép đầy đủ hóa là khớp trên các môđun hữu hạn sinh trên một vành Noether (@thm:acmp-exact), và khi đó $\hat{A} \otimes_A M \cong \hat{M}$ (@prop:acmp-tensor).
- Đầy đủ hóa của một vành Noether là Noether (@thm:acmp-noetherian), và các vành chuỗi lũy thừa trên nó cũng vậy (@cor:acmp-power-series).
- Với $M$ hữu hạn sinh trên một vành Noether, $\bigcap I^nM$ bị triệt tiêu bởi một $1 - r$ nào đó với $r \in I$. Nó bằng $0$ nếu $I$ nằm trong căn Jacobson, và $\bigcap I^n = 0$ trong một miền nguyên với $I \neq A$ (@thm:acmp-krull-intersection). Vậy một vành địa phương Noether nhúng vào đầy đủ hóa của nó (@cor:acmp-embeds). Không có giả thiết Noether thì điều này có thể sai (@ex:acmp-roots-of-x).
- Trong một vành địa phương đầy đủ, một nghiệm đơn modulo $\mathfrak{m}$ nâng lên thành đúng một nghiệm (@prop:acmp-hensel). Phương pháp Newton nhân đôi số chữ số đúng sau mỗi bước (@alg:acmp-newton).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat{A}$, $\hat{M}$ | các đầy đủ hóa $I$-adic của một vành và một môđun | @sec:acmp-completion |
| $\mathbb{Z}_p$ | vành các số nguyên $p$-adic | @sec:acmp-completion |
| $k[[x]]$ | vành chuỗi lũy thừa trên $k$ | @sec:acmp-opening |
| $A[[x_1, \dots, x_n]]$ | vành chuỗi lũy thừa trên một vành $A$ | @sec:acmp-completion |
| $A[It]$ | đại số Rees của một iđêan $I$ | @sec:acmp-artin-rees |
| $\operatorname{gr}_I(A)$ | vành phân bậc liên kết $\bigoplus I^n/I^{n+1}$ | @sec:acmp-noetherian |
| $\operatorname{in}(f)$ | dạng đầu của một phần tử $f$ | @sec:acmp-noetherian |
