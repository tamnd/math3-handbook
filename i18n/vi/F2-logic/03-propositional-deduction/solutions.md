---
title: Lời giải
source: content/F2-logic/03-propositional-deduction/solutions.md
source_hash: "4d0d8c95"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pnd-why
1. $2^{30}$ hàng, nhiều hơn $10^9$. Lý do: nếu phép hội đúng thì mỗi thành phần của nó đúng, và $p_1$ là một trong số đó.
2. Chỉ có $p \to q$. Hai cái còn lại là các khẳng định về công thức, thuộc siêu ngôn ngữ.
3. Tính chất 3 không thỏa: hệ chứng minh được $\bot$ từ tập giả thiết rỗng, và $\bot$ không phải là hệ quả của $\emptyset$. Các tính chất 1, 2 và 4 có thể thỏa, chẳng hạn với một hệ có quy tắc duy nhất “suy ra một công thức bất kỳ từ tập tiền đề rỗng”.
:::

::: answer chk:pnd-trees
1. Có, theo bước 1 của @def:pnd-derivation. Nó cho thấy $p \vdash p$, và $\Gamma \vdash p$ với mỗi $\Gamma$ chứa $p$.
2. Nó cho thấy $\Gamma \vdash p \wedge q$ với mỗi $\Gamma$ chứa $p$ và $q$.
3. Không. Quy tắc ${\to}\mathrm{I}^1$ rút bỏ $p$, và tiền đề của nó có cặp mở $(q, 1)$ với $q \neq p$, nên điều kiện của bước 2 không thỏa.
:::

::: answer chk:pnd-and-implies
1. Giả sử $[\varphi]^1$ và $[\psi]^2$. ${\wedge}\mathrm{I}$ cho $\varphi \wedge \psi$, và ${\to}\mathrm{E}$ cùng với $(\varphi \wedge \psi) \to \chi$ cho $\chi$. Khi đó ${\to}\mathrm{I}^2$ cho $\psi \to \chi$, và ${\to}\mathrm{I}^1$ cho $\varphi \to (\psi \to \chi)$.
2. Từ $[\varphi \wedge \psi]^1$, ${\wedge}\mathrm{E}$ cho $\varphi$, và ${\to}\mathrm{I}^1$ cho công thức thứ nhất. Từ hai lá $[\varphi]^1$, ${\wedge}\mathrm{I}$ cho $\varphi \wedge \varphi$, và ${\to}\mathrm{I}^1$ rút bỏ cả hai lá.
3. ${\wedge}\mathrm{E}$ (cả hai dạng), với tiền đề chính $\varphi \wedge \psi$; ${\to}\mathrm{E}$, với tiền đề chính $\varphi \to \psi$ (tiền đề phụ là $\varphi$); ${\vee}\mathrm{E}$, với tiền đề chính $\varphi \vee \psi$; và ${\bot}\mathrm{E}$, với tiền đề chính $\bot$. RAA nằm ở hàng của $\bot$, nhưng nó không thuộc loại nào trong hai loại.
:::

::: answer chk:pnd-or-negation
1. Giả sử $[\neg (p \vee q)]^1$. Từ $p$, ${\vee}\mathrm{I}$ cho $p \vee q$, và ${\to}\mathrm{E}$ cho $\bot$. Khi đó ${\to}\mathrm{I}^1$ cho $\neg \neg (p \vee q)$.
2. Dùng ${\vee}\mathrm{E}^{1, 2}$ trên $\varphi \vee \psi$. Trong trường hợp $[\varphi]^1$, ${\to}\mathrm{E}$ cùng với $\neg \varphi$ cho $\bot$, và ${\bot}\mathrm{E}$ cho $\psi$. Trường hợp $[\psi]^2$ là lá $\psi$. Quy tắc ${\bot}\mathrm{E}$ xử lý trường hợp $\varphi$.
3. Có. Điều kiện của bước 2 được kiểm tra riêng trong từng tiền đề: nhãn 1 rút bỏ $\varphi$ trong trường hợp thứ nhất và $\psi$ trong trường hợp thứ hai.
:::

::: answer chk:pnd-classical
1. Giả sử $[\neg \neg \neg \varphi]^1$ và $[\varphi]^2$. Từ $[\neg \varphi]^3$ và $\varphi$ được $\bot$, và ${\to}\mathrm{I}^3$ cho $\neg \neg \varphi$. Cùng với $\neg \neg \neg \varphi$, ${\to}\mathrm{E}$ cho $\bot$. Khi đó ${\to}\mathrm{I}^2$ cho $\neg \varphi$, và ${\to}\mathrm{I}^1$ cho công thức cần tìm.
2. Giả sử $[\neg \psi]^1$ và $[\neg \varphi]^2$. ${\to}\mathrm{E}$ cùng với $\neg \varphi \to \psi$ cho $\psi$, và cùng với $\neg \psi$ nó cho $\bot$. $\mathrm{RAA}^2$ cho $\varphi$, và ${\to}\mathrm{I}^1$ cho $\neg \psi \to \varphi$. Bước $\mathrm{RAA}^2$ cần RAA; thay vào đó ${\to}\mathrm{I}^2$ chỉ cho $\neg \neg \varphi$.
3. Có. Theo @def:pnd-intuitionistic chỉ có RAA bị loại ra, và ${\bot}\mathrm{E}$ là một trong chín quy tắc của logic trực giác.
:::

::: answer chk:pnd-derived-rules
1. $$ \dfrac{\dfrac{\neg \psi \quad \dfrac{\varphi \to \psi \quad [\varphi]^1}{\psi}\ {\to}\mathrm{E}}{\bot}\ {\to}\mathrm{E}}{\neg \varphi}\ {\to}\mathrm{I}^1 $$
2. Áp dụng chiều từ trái sang phải của @prop:pnd-move-assumption hai lần: $\varphi, \psi \vdash \varphi \wedge \psi$ cho $\varphi \vdash \psi \to \varphi \wedge \psi$, và điều này cho $\vdash \varphi \to (\psi \to \varphi \wedge \psi)$.
3. Không. Cho $\Gamma = \{p_1, p_2, \dots\}$ và $\varphi = p_1 \wedge \dots \wedge p_{11}$. Mười bước ${\wedge}\mathrm{I}$ cho $\Gamma \vdash \varphi$. Một tập con $\Gamma_0$ gồm mười công thức thiếu một $p_i$ nào đó với $i \leq 11$. Phép gán làm cho $p_i$ sai và các biến khác đúng thỏa $\Gamma_0$ nhưng không thỏa $\varphi$, nên $\Gamma_0 \nvdash \varphi$ theo định lý đúng đắn của Chương 4.
:::

::: answer chk:pnd-hilbert
1. H1, với $\varphi = p \to q$ và $\psi = r$.
2. Từ $\varphi \to \psi$, $\psi \to \chi$ và $\varphi$, các dòng $\varphi$, $\varphi \to \psi$, $\psi$, $\psi \to \chi$, $\chi$ là một phép suy dẫn Hilbert, với modus ponens ở các dòng 3 và 5. @thm:pnd-deduction chuyển $\varphi$ sang vế phải.
3. Không. Trong chứng minh của @thm:pnd-hilbert-equivalent, một phép suy dẫn Hilbert với H1, H2 và modus ponens trở thành một phép suy dẫn trong suy diễn tự nhiên dùng @ex:pnd-h1, @ex:pnd-h2 và ${\to}\mathrm{E}$, không dùng RAA. Vậy sẽ suy ra $\vdash_{\mathrm{i}} \neg \neg p \to p$, và @sec:pnd-classical nói rằng điều này sai.
:::

::: answer chk:pnd-checking
1. `(impI 1 {p → (q → p)} (impI 2 {q → p} (hyp 1 {p})))`, văn bản trong @sec:pnd-checking.
2. Một lỗi: giả thiết $q$ có nhãn 1, mà nhãn này rút bỏ $p$.
3. Không. Dòng 3 nằm trong hộp của các dòng 2 và 3, và hộp đó kết thúc trước khi dòng 4 mở một hộp mới. Dòng 5 nằm ngoài hộp đó, và một dòng chỉ được dẫn ra các dòng của hộp của chính nó hoặc của một hộp bao ngoài.
:::

## Bài tập

::: solution exr:pnd-derive-basic
1. Từ $[p \wedge q]^1$, ${\wedge}\mathrm{E}$ cho $p$, ${\vee}\mathrm{I}$ cho $p \vee q$, và ${\to}\mathrm{I}^1$ cho công thức cần tìm.
2. Giả sử $[q]^1$ và $[p]^2$. ${\to}\mathrm{E}$ trên $p \to (q \to r)$ và $p$ cho $q \to r$, và cùng với $q$ nó cho $r$. Khi đó ${\to}\mathrm{I}^2$ cho $p \to r$, và ${\to}\mathrm{I}^1$ cho $q \to (p \to r)$.
3. Giả sử $[p \to q]^1$, $[q \to r]^2$ và $[p]^3$. Hai bước ${\to}\mathrm{E}$ cho $q$ rồi $r$. Khi đó ${\to}\mathrm{I}^3$, ${\to}\mathrm{I}^2$ và ${\to}\mathrm{I}^1$ cho công thức cần tìm.
4. ${\vee}\mathrm{E}^{1, 2}$ với tiền đề chính $p \vee p$ và hai trường hợp $[p]^1$ và $[p]^2$, mỗi trường hợp là một phép suy dẫn một nút của $p$:
$$ \dfrac{p \vee p \quad [p]^1 \quad [p]^2}{p}\ {\vee}\mathrm{E}^{1, 2} $$
:::

::: solution exr:pnd-find-fault
1. ${\to}\mathrm{I}^1$ rút bỏ $q$, nhưng tiền đề của nó có cặp mở $(p, 1)$, nên điều kiện của bước 2 không thỏa. Cây không phải là một phép suy dẫn. Với nhãn 0 trên lá $p$, nó là một phép suy dẫn của $q \to (p \vee q)$ từ $p$.
2. Đây không phải là một thể hiện của ${\to}\mathrm{E}$, quy tắc từ $p \to q$ và $p$ cho $q$. Bước này là ngụy biện khẳng định hệ quả, và cây không phải là một phép suy dẫn. Phép gán $p = 0$, $q = 1$ cho thấy $p \to q, q \nvDash p$.
3. Trong ${\vee}\mathrm{E}$ cả hai trường hợp phải kết thúc bằng kết luận của quy tắc. Trường hợp $[q]^2$ kết thúc bằng $p \vee q$, không phải $p$, nên cây không phải là một thể hiện của quy tắc và không phải là một phép suy dẫn.
4. Lá $p$ bên phải nằm ngoài tiền đề của ${\to}\mathrm{I}^1$, nên không quy tắc nào rút bỏ nó, và dấu ngoặc vuông là sai. Như một cây với lá bên phải mở, nó là một phép suy dẫn với các giả thiết mở $\{(p, 1)\}$. Nó cho thấy $p \vdash (p \to p) \wedge p$, không phải $\vdash (p \to p) \wedge p$.
:::

::: solution exr:pnd-open-assumptions
1. Không quy tắc nào rút bỏ, nên các giả thiết mở là $(p \wedge q, 0)$ và $(r, 1)$, và cây cho thấy $p \wedge q, r \vdash p \wedge (r \vee s)$.
2. ${\vee}\mathrm{E}^{1, 2}$ chỉ rút bỏ nhãn 1 trong trường hợp thứ nhất và nhãn 2 trong trường hợp thứ hai. Tiền đề chính $p \vee q$ không nằm trong trường hợp nào, nên $(p \vee q, 1)$ vẫn mở, và cây cho thấy $p \vee q \vdash q \vee p$.
3. Không có ${\to}\mathrm{I}^1$ thì hai lá $\varphi \wedge \psi$ là mở: các giả thiết mở là $(\varphi \to (\psi \to \chi), 0)$ và $(\varphi \wedge \psi, 1)$, và cây cho thấy $\varphi \to (\psi \to \chi), \varphi \wedge \psi \vdash \chi$.
:::

::: solution exr:pnd-negation
1. Giả sử $[\neg \neg \varphi]^1$ và $[\neg \psi]^2$. Từ $[\varphi]^3$ và $\varphi \to \psi$ được $\psi$, và cùng với $\neg \psi$ được $\bot$; ${\to}\mathrm{I}^3$ cho $\neg \varphi$. Cùng với $\neg \neg \varphi$, ${\to}\mathrm{E}$ cho $\bot$. Khi đó ${\to}\mathrm{I}^2$ cho $\neg \neg \psi$, và ${\to}\mathrm{I}^1$ cho công thức cần tìm.
2. Giả sử $[\varphi \leftrightarrow \neg \varphi]^1$, và được $\varphi \to \neg \varphi$ và $\neg \varphi \to \varphi$ bằng ${\wedge}\mathrm{E}$. Từ $[\varphi]^2$, $\varphi \to \neg \varphi$ cho $\neg \varphi$, và cùng với $\varphi$ ta được $\bot$; ${\to}\mathrm{I}^2$ cho $\neg \varphi$. Khi đó $\neg \varphi \to \varphi$ cho $\varphi$, và một bản sao thứ hai của phép suy dẫn của $\neg \varphi$ cho $\bot$. ${\to}\mathrm{I}^1$ cho $\neg (\varphi \leftrightarrow \neg \varphi)$.
3. Giả sử $[\neg \varphi \wedge \neg \psi]^1$. Dùng ${\vee}\mathrm{E}^{2, 3}$ trên $\varphi \vee \psi$: trong trường hợp $[\varphi]^2$, ${\wedge}\mathrm{E}$ cho $\neg \varphi$ và ${\to}\mathrm{E}$ cho $\bot$; trường hợp $[\psi]^3$ cũng vậy với $\neg \psi$. Khi đó ${\to}\mathrm{I}^1$ cho $\neg (\neg \varphi \wedge \neg \psi)$.

Không phép suy dẫn nào dùng RAA.
:::

::: solution exr:pnd-distributive
1. Từ $\varphi \wedge (\psi \vee \chi)$, ${\wedge}\mathrm{E}$ cho $\varphi$ và $\psi \vee \chi$. Dùng ${\vee}\mathrm{E}^{1, 2}$ trên $\psi \vee \chi$: từ $[\psi]^1$, ${\wedge}\mathrm{I}$ cùng với $\varphi$ cho $\varphi \wedge \psi$ và ${\vee}\mathrm{I}$ cho phép tuyển; trường hợp $[\chi]^2$ cũng vậy. Ngược lại, dùng ${\vee}\mathrm{E}^{1, 2}$ trên $(\varphi \wedge \psi) \vee (\varphi \wedge \chi)$: từ $[\varphi \wedge \psi]^1$, ${\wedge}\mathrm{E}$ cho $\varphi$ và $\psi$, ${\vee}\mathrm{I}$ cho $\psi \vee \chi$, và ${\wedge}\mathrm{I}$ cho $\varphi \wedge (\psi \vee \chi)$; trường hợp $[\varphi \wedge \chi]^2$ cũng vậy.
2. Dùng ${\vee}\mathrm{E}^{1, 2}$ trên $\varphi \vee (\psi \wedge \chi)$. Từ $[\varphi]^1$, ${\vee}\mathrm{I}$ cho $\varphi \vee \psi$ và $\varphi \vee \chi$, và ${\wedge}\mathrm{I}$ ghép chúng lại. Từ $[\psi \wedge \chi]^2$, ${\wedge}\mathrm{E}$ và ${\vee}\mathrm{I}$ cho cùng hai công thức đó. Ngược lại, ${\wedge}\mathrm{E}$ cho $\varphi \vee \psi$ và $\varphi \vee \chi$. Dùng ${\vee}\mathrm{E}^{1, 2}$ trên $\varphi \vee \psi$. Trong trường hợp $[\varphi]^1$, ${\vee}\mathrm{I}$ cho $\varphi \vee (\psi \wedge \chi)$. Trong trường hợp $[\psi]^2$, dùng ${\vee}\mathrm{E}^{3, 4}$ trên $\varphi \vee \chi$: từ $[\varphi]^3$, dùng ${\vee}\mathrm{I}$; từ $[\chi]^4$, ${\wedge}\mathrm{I}$ cùng với $[\psi]^2$ cho $\psi \wedge \chi$, và ${\vee}\mathrm{I}$ cho mục tiêu.
:::

::: solution exr:pnd-linear
Viết $\theta = (\varphi \to \psi) \vee (\psi \to \varphi)$.

1. Dùng ${\vee}\mathrm{E}^{1, 2}$ trên $\varphi \vee \neg \varphi$. Trong trường hợp $[\varphi]^1$, ${\to}\mathrm{I}^3$ cho $\psi \to \varphi$ mà không rút bỏ gì, và ${\vee}\mathrm{I}$ cho $\theta$. Trong trường hợp $[\neg \varphi]^2$, từ $[\varphi]^4$ được $\bot$, rồi $\psi$ bằng ${\bot}\mathrm{E}$, rồi $\varphi \to \psi$ bằng ${\to}\mathrm{I}^4$, và ${\vee}\mathrm{I}$ cho $\theta$. Điều này cho thấy $\varphi \vee \neg \varphi \vdash \theta$, và @prop:pnd-cut cùng với @prop:pnd-excluded-middle cho $\vdash \theta$.
2. Giả sử $[\neg \theta]^1$. Từ $[\varphi]^2$, ${\to}\mathrm{I}^3$ cho $\psi \to \varphi$, ${\vee}\mathrm{I}$ cho $\theta$, và cùng với $\neg \theta$ ta được $\bot$; ${\to}\mathrm{I}^2$ cho $\neg \varphi$. Từ $[\varphi]^4$ và $\neg \varphi$ được $\bot$, rồi $\psi$ bằng ${\bot}\mathrm{E}$, và $\varphi \to \psi$ bằng ${\to}\mathrm{I}^4$. ${\vee}\mathrm{I}$ cho $\theta$, và cùng với $\neg \theta$ ta được $\bot$. $\mathrm{RAA}^1$ cho $\theta$.
3. Nó nói rằng trong hai mệnh đề bất kỳ thì một mệnh đề kéo theo mệnh đề kia, ngay cả với hai mệnh đề không liên quan gì đến nhau, như “trời mưa” và “7 là số nguyên tố”. Trong logic, $\varphi \to \psi$ đúng mỗi khi $\psi$ đúng, và $\psi \to \varphi$ đúng mỗi khi $\psi$ sai. Phép kéo theo của chương này không đòi hỏi một mối liên hệ giữa các thành phần của nó.
:::

::: solution exr:pnd-iff
1. Từ $[\varphi \leftrightarrow \psi]^1$, ${\wedge}\mathrm{E}$ cho $\varphi \to \psi$ và $\psi \to \varphi$, ${\wedge}\mathrm{I}$ ghép chúng theo thứ tự ngược lại, và ${\to}\mathrm{I}^1$ cho công thức cần tìm.
2. ${\wedge}\mathrm{E}$ cho bốn phép kéo theo. Từ $[\varphi]^1$, hai bước ${\to}\mathrm{E}$ cho $\psi$ và $\chi$, và ${\to}\mathrm{I}^1$ cho $\varphi \to \chi$. Tương tự được $\chi \to \varphi$, và ${\wedge}\mathrm{I}$ ghép chúng lại.
3. Với $\neg \varphi \to \neg \psi$: giả sử $[\neg \varphi]^1$ và $[\psi]^2$; $\psi \to \varphi$ cho $\varphi$, và $\neg \varphi$ cho $\bot$; ${\to}\mathrm{I}^2$ cho $\neg \psi$ và ${\to}\mathrm{I}^1$ cho phép kéo theo. Với $\neg \psi \to \neg \varphi$, dùng $\varphi \to \psi$ theo cùng cách, và ghép bằng ${\wedge}\mathrm{I}$. Không bước nào dùng RAA.
:::

::: solution exr:pnd-fitch-to-tree
1. Cây cho thấy $\vdash ((p \to q) \wedge (p \to r)) \to (p \to (q \wedge r))$. Viết $\alpha = (p \to q) \wedge (p \to r)$. Phía trên ${\wedge}\mathrm{I}$ hai nhánh là
$$ \dfrac{\dfrac{[\alpha]^1}{p \to q}\ {\wedge}\mathrm{E} \quad [p]^2}{q}\ {\to}\mathrm{E} \qquad \dfrac{\dfrac{[\alpha]^1}{p \to r}\ {\wedge}\mathrm{E} \quad [p]^2}{r}\ {\to}\mathrm{E} $$
và phía dưới $q \wedge r$ là ${\to}\mathrm{I}^2$ và ${\to}\mathrm{I}^1$. Cây có 11 nút cho 9 dòng, vì các dòng 1 và 2 mỗi dòng được dẫn ra hai lần và mỗi dòng cho hai lá.
2. Bảy dòng: 1 $\varphi \to (\psi \to \chi)$, giả thiết; 2 $\varphi \wedge \psi$, giả thiết; 3 $\varphi$, ${\wedge}\mathrm{E}$ 2; 4 $\psi \to \chi$, ${\to}\mathrm{E}$ 1, 3; 5 $\psi$, ${\wedge}\mathrm{E}$ 2; 6 $\chi$, ${\to}\mathrm{E}$ 4, 5; 7 $(\varphi \wedge \psi) \to \chi$, ${\to}\mathrm{I}$ [2, 6]. Hộp của dòng 1 không bao giờ được đóng, vì giả thiết của nó vẫn mở. Cây có 8 nút, vì dòng 2 được dẫn ra hai lần.
:::

::: solution exr:pnd-labels
1. Cho $D'$ là kết quả. Ta chứng minh bằng quy nạp trên $D$, cho mọi cặp cùng lúc, rằng $D'$ là một phép suy dẫn có kết luận của $D$ mà các giả thiết mở là các giả thiết mở của $D$ với $(\varphi, n)$ được thay bằng $(\varphi, 0)$. Với một cây một nút, khẳng định đúng theo bước 1. Cho $D$ kết thúc bằng một quy tắc $R$ và các tiền đề $D_i$. Nếu $R$ rút bỏ $\varphi$ với nhãn $n$ trong tiền đề $i$, các lá $(\varphi, n)$ của $D_i$ không mở trong $D$, và $D_i$ giữ nguyên. Trong mỗi tiền đề khác, các lá $(\varphi, n)$ mở trong $D$ thì mở trong $D_i$, và giả thiết quy nạp áp dụng được. Điều kiện của bước 2 vẫn thỏa: không quy tắc nào có nhãn $0$, nên các cặp mới $(\varphi, 0)$ không gặp điều kiện nào, và các cặp khác không đổi.
2. Chứng minh của phần 1 vẫn đúng với một nhãn mới bất kỳ $m$ thay cho $0$, nếu $m$ không xuất hiện ở đâu trong $D$. Bây giờ cho $L$ là các nhãn lớn hơn mọi nhãn của $D$. Bằng quy nạp trên $D$, ta đánh nhãn lại $D$ với các nhãn quy tắc lấy từ $L$, tất cả khác nhau, và để nguyên các lá mở. Tại một quy tắc $R$ với các tiền đề $D_i$, hãy chia $L$ thành các tập vô hạn rời nhau $L_0, L_1, \dots, L_k$, và đánh nhãn lại mỗi $D_i$ với các nhãn từ $L_i$. Sau đó chọn các nhãn mới từ $L_0$ cho $R$, hai nhãn khác nhau với ${\vee}\mathrm{E}$. Nếu $R$ đã rút bỏ $\psi$ với nhãn $n$ trong tiền đề $i$, hãy đổi nhãn của các lá mở $(\psi, n)$ của $D_i$ thành nhãn mới của $R$, theo phần 1 với nhãn đó. Kết quả là một phép suy dẫn có cùng kết luận và cùng các giả thiết mở.
3. Cho $R$ là quy tắc có nhãn $n$, và cho một lá $(\varphi, n)$ nằm trong tiền đề mà $R$ chỉ ra cho $n$. Không quy tắc nào khác có nhãn $n$, nên không quy tắc nào giữa lá và $R$ gỡ cặp đó, và $R$ gỡ nó. Ngược lại, chỉ một quy tắc có nhãn $n$ mới gỡ cặp $(\varphi, n)$, và chỉ trong tiền đề mà nó chỉ ra, nên quy tắc đó phải là $R$.
:::

::: solution exr:pnd-compute
1. Văn bản của ba phép suy dẫn nằm ở dưới. Bộ kiểm tra trả về các giả thiết mở $p \vee q$, không có gì, và $p \to (q \to r)$.
2. Với nhãn 0 trên các lá mở và `orI2` cho bước từ $q$ tới $p \vee q$, bộ kiểm tra bác bỏ các cây 1 tới 3. Các thông báo của nó là “the assumption p has label 1, which discharges q”, “the rule impE does not give p” và “the rule orE does not give p”. Nó chấp nhận cây 4, với giả thiết mở $p$, và `Derives` với danh sách rỗng báo “the open assumption p is not in the list”.
3. 18 nút. Dòng 1 là một thể hiện của H2 và trở thành cây của @ex:pnd-h2 với 10 nút. Các dòng 2 và 4 là các thể hiện của H1 và mỗi dòng trở thành một cây 3 nút. Các dòng 3 và 5 mỗi dòng thêm một nút ${\to}\mathrm{E}$. Phép suy dẫn trực tiếp, $[\varphi]^1$ và ${\to}\mathrm{I}^1$, có 2 nút.

```text
(orE 1 2 {q ∨ p} (hyp 0 {p ∨ q})
  (orI2 {q ∨ p} (hyp 1 {p})) (orI1 {q ∨ p} (hyp 2 {q})))

(impI 1 {((p → q) → p) → p} (raa 2 {p} (impE {⊥} (hyp 2 {¬p})
  (impE {p} (hyp 1 {(p → q) → p})
    (impI 3 {p → q} (botE {q} (impE {⊥} (hyp 2 {¬p}) (hyp 3 {p}))))))))

(impI 1 {(p ∧ q) → r} (impE {r}
  (impE {q → r} (hyp 0 {p → (q → r)}) (andE1 {p} (hyp 1 {p ∧ q})))
  (andE2 {q} (hyp 1 {p ∧ q}))))
```
:::

::: solution exr:pnd-deduce-bound
1. Trường hợp 2 và trường hợp 3 thêm ba dòng cho mỗi dòng của phép suy dẫn đã cho. Trường hợp 1 thêm năm dòng ở lần đầu và không thêm gì sau đó, vì dòng $\varphi \to \varphi$ có thể được dẫn ra lại. Nếu có $c$ dòng là giả thiết $\varphi$, kết quả có $3(m - c) + 5 \leq 3m + 2$ dòng khi $c \geq 1$, và $3m$ dòng khi $c = 0$. Cận đạt được khi có đúng một dòng là giả thiết $\varphi$.
2. Mười bảy dòng, $3 \cdot 5 + 2$. Các dòng 1 tới 5 là phép suy dẫn của $p \to p$ của @ex:pnd-hilbert-identity. Các dòng 6 tới 8 là $p \to q$, thể hiện H1 $(p \to q) \to (p \to (p \to q))$ và $p \to (p \to q)$. Các dòng 9 tới 11 là thể hiện H2 $(p \to (p \to q)) \to ((p \to p) \to (p \to q))$, $(p \to p) \to (p \to q)$ và $p \to q$. Các dòng 12 tới 14 là $q \to r$, $(q \to r) \to (p \to (q \to r))$ và $p \to (q \to r)$. Các dòng 15 tới 17 là $(p \to (q \to r)) \to ((p \to q) \to (p \to r))$, $(p \to q) \to (p \to r)$ và $p \to r$. Chương trình `Deduce` cho cùng các dòng đó.
3. Nếu $m_j$ là độ dài sau $j$ bước thì $m_j + 1 \leq 3 (m_{j-1} + 1)$, nên $m_k \leq 3^k (m + 1) - 1$.
:::

::: solution exr:pnd-hilbert-all
1. Chứng minh của @thm:pnd-deduction chỉ dùng H1, H2 và modus ponens, và nó xử lý mỗi tiên đề ở trường hợp 2. Các tiên đề mới là tiên đề, nên cùng chứng minh đó vẫn đúng.
2. Nếu $\Gamma \vdash_{\mathrm{H}} \varphi$, hãy thay mỗi tiên đề bằng một phép suy dẫn của nó trong suy diễn tự nhiên và mỗi bước modus ponens bằng ${\to}\mathrm{E}$, như trong @thm:pnd-hilbert-equivalent. Các tiên đề mới có các phép suy dẫn trực giác ngắn; với tiên đề cuối, giả sử $[\varphi \to \chi]^1$, $[\psi \to \chi]^2$, $[\varphi \vee \psi]^3$, dùng ${\vee}\mathrm{E}$ trên $\varphi \vee \psi$ với ${\to}\mathrm{E}$ trong mỗi trường hợp, và rút bỏ ba giả thiết. Ngược lại, hãy mở rộng phép quy nạp trong chứng minh của @thm:pnd-hilbert-equivalent thêm bốn trường hợp. ${\wedge}\mathrm{I}$: từ $\Delta \vdash_{\mathrm{H}} \varphi$ và $\Delta \vdash_{\mathrm{H}} \psi$, dùng tiên đề $\varphi \to (\psi \to \varphi \wedge \psi)$ và hai bước modus ponens. ${\wedge}\mathrm{E}$ và ${\vee}\mathrm{I}$: một tiên đề và một bước. ${\vee}\mathrm{E}$: ta có $\Delta \vdash_{\mathrm{H}} \varphi \vee \psi$, $\Delta \cup \{\varphi\} \vdash_{\mathrm{H}} \chi$ và $\Delta \cup \{\psi\} \vdash_{\mathrm{H}} \chi$. Phần 1 cho $\varphi \to \chi$ và $\psi \to \chi$ từ $\Delta$, và tiên đề cuối cùng với ba bước cho $\chi$.
:::

::: solution exr:pnd-cut-size
1. Mỗi lá trong $k$ lá trở thành một bản sao của $D$, nên kết quả có $e - k + k d$ nút.
2. $E_i$ là ${\to}\mathrm{E}$ trên $\alpha_i$ và $p_{i-1}$, cho $p_{i-1} \to p_i$, rồi ${\to}\mathrm{E}$ với một lá thứ hai $p_{i-1}$; nó có 5 nút và hai lá $p_{i-1}$. Cho $N_i$ là kích thước của phép suy dẫn của $p_i$. Khi đó $N_1 = 5$ và $N_i = 5 - 2 + 2 N_{i-1} = 2 N_{i-1} + 3$, nên $N_n + 3 = 2 (N_{n-1} + 3)$ và $N_n = 2^{n+2} - 3$.
3. Trước hết hãy suy dẫn $p_{i-1} \to p_i$ từ $\alpha_i$ mà không có giả thiết mở nào khác: từ $\alpha_i$ và $[p_{i-1}]^1$ được $p_{i-1} \to p_i$, cùng với một $[p_{i-1}]^1$ thứ hai được $p_i$, và ${\to}\mathrm{I}^1$ cho $p_{i-1} \to p_i$, trong 6 nút. Sau đó một bước ${\to}\mathrm{E}$ với phép suy dẫn của $p_{i-1}$ cho $p_i$. Mỗi bước thêm 7 nút, và phép suy dẫn của $p_n$ có $7n + 1$ nút. Đặt công thức được dùng hai lần phía sau một phép kéo theo giúp giữ chỉ một bản sao của phép suy dẫn của $p_{i-1}$.
:::

::: solution exr:pnd-peirce-em
1. Giả sử $[(\varphi \to \psi) \to \varphi]^1$, và dùng ${\vee}\mathrm{E}^{2, 3}$ trên $\varphi \vee \neg \varphi$. Trường hợp $[\varphi]^2$ là lá $\varphi$. Trong trường hợp $[\neg \varphi]^3$, từ $[\varphi]^4$ được $\bot$, rồi $\psi$ bằng ${\bot}\mathrm{E}$ và $\varphi \to \psi$ bằng ${\to}\mathrm{I}^4$, và giả thiết 1 cho $\varphi$. Sau đó dùng ${\to}\mathrm{I}^1$.
2. Giả sử $[\neg \neg \varphi]^1$, và dùng ${\vee}\mathrm{E}^{2, 3}$ trên $\varphi \vee \neg \varphi$. Trường hợp $[\varphi]^2$ là lá. Trong trường hợp $[\neg \varphi]^3$, ${\to}\mathrm{E}$ cho $\bot$ và ${\bot}\mathrm{E}$ cho $\varphi$. Sau đó dùng ${\to}\mathrm{I}^1$.
3. Nếu $\Gamma \cup \mathrm{EM} \vdash_{\mathrm{i}} \varphi$ thì $\Gamma \cup \mathrm{EM} \vdash \varphi$, và @prop:pnd-excluded-middle cùng với @prop:pnd-cut gỡ bỏ hữu hạn phần tử của $\mathrm{EM}$ mà phép suy dẫn dùng. Ngược lại, hãy thay mỗi bước $\mathrm{RAA}^n$ của một phép suy dẫn, từ một phép suy dẫn $D$ của $\bot$ tới $\psi$, bằng ${\vee}\mathrm{E}$ với các nhãn $m$ và $n$, trong đó $m$ là nhãn mới:
$$ \dfrac{\psi \vee \neg \psi \qquad [\psi]^m \qquad \dfrac{D}{\psi}\ {\bot}\mathrm{E}}{\psi}\ {\vee}\mathrm{E}^{m, n} $$
Quy tắc rút bỏ trong $D$ cùng các lá $\neg \psi$ như $\mathrm{RAA}^n$, và lá $\psi \vee \neg \psi$ vẫn mở. Bằng quy nạp trên phép suy dẫn, kết quả là một phép suy dẫn trực giác của $\varphi$ từ $\Gamma \cup \mathrm{EM}$.
:::

::: solution exr:pnd-glivenko-one
1. Giả sử $[\neg (\neg \neg \varphi \to \varphi)]^1$. Từ $[\varphi]^2$, ${\to}\mathrm{I}^3$ cho $\neg \neg \varphi \to \varphi$ mà không rút bỏ gì, và cùng với giả thiết 1 ta được $\bot$; ${\to}\mathrm{I}^2$ cho $\neg \varphi$. Từ $[\neg \neg \varphi]^4$ và $\neg \varphi$ được $\bot$, rồi $\varphi$ bằng ${\bot}\mathrm{E}$, và $\neg \neg \varphi \to \varphi$ bằng ${\to}\mathrm{I}^4$. Cùng với giả thiết 1 ta được $\bot$, và ${\to}\mathrm{I}^1$ cho công thức cần tìm.
2. Cho $P$ là công thức Peirce, và giả sử $[\neg P]^1$. Từ $[\varphi]^2$, ${\to}\mathrm{I}^3$ cho $P$ mà không rút bỏ gì, nên ta được $\bot$, và ${\to}\mathrm{I}^2$ cho $\neg \varphi$. Bây giờ hãy suy dẫn $P$ như trong chứng minh của @prop:pnd-peirce, với $\neg \varphi$ này thay cho giả thiết $[\neg \varphi]^2$: từ $[(\varphi \to \psi) \to \varphi]^4$ và $\varphi \to \psi$, công thức này đến từ $\neg \varphi$ bằng ${\bot}\mathrm{E}$ và ${\to}\mathrm{I}$, được $\varphi$; ${\to}\mathrm{I}^4$ cho $P$. Cùng với $\neg P$ ta được $\bot$, và ${\to}\mathrm{I}^1$ cho $\neg \neg P$.
3. Lấy phép suy dẫn của phần 2 của @exr:pnd-linear, và thay bước cuối $\mathrm{RAA}^1$ của nó bằng ${\to}\mathrm{I}^1$.

Trong mỗi phần, mẹo đều như nhau: suy dẫn $\neg \varphi$ từ phủ định của mục tiêu, rồi dùng $\neg \varphi$ ở chỗ mà phép suy dẫn cổ điển đã dùng RAA.
:::

::: solution exr:pnd-gentzen
1. Trong NJ với $\neg$ là một phép nối: từ $[\neg \varphi]^1$ và $[\varphi]^2$, ${\neg}\mathrm{E}$ cho $\bot$, và ${\to}\mathrm{I}^2$, ${\to}\mathrm{I}^1$ cho $\neg \varphi \to (\varphi \to \bot)$. Từ $[\varphi \to \bot]^1$ và $[\varphi]^2$, ${\to}\mathrm{E}$ cho $\bot$, ${\neg}\mathrm{I}^2$ cho $\neg \varphi$, và ${\to}\mathrm{I}^1$ cho $(\varphi \to \bot) \to \neg \varphi$. Vậy $\neg \varphi$ và $\varphi \to \bot$ có thể thay thế cho nhau, và ${\neg}\mathrm{I}$ và ${\neg}\mathrm{E}$ trở thành ${\to}\mathrm{I}$ và ${\to}\mathrm{E}$ cho $\varphi \to \bot$. Các quy tắc khác của NJ là các quy tắc của chương này trừ RAA.
2. Theo phần 1, NK suy dẫn $\varphi$ từ $\Gamma$ đúng khi $\Gamma \cup \mathrm{EM} \vdash_{\mathrm{i}} \varphi$. Theo phần 3 của @exr:pnd-peirce-em, điều này đúng khi và chỉ khi $\Gamma \vdash \varphi$.
3. Từ tiên đề $p \Rightarrow p$, quy tắc cho $\neg$ cho $\Rightarrow p, \neg p$. Quy tắc cho $\vee$ trên $\neg p$ cho $\Rightarrow p, p \vee \neg p$, và trên $p$ nó cho $\Rightarrow p \vee \neg p, p \vee \neg p$. Phép co cho $\Rightarrow p \vee \neg p$. Bước cho $\neg$ chuyển $p$ sang vế phải, ở đó nó phải đứng cạnh $\neg p$ cho tới khi quy tắc cho $\vee$ ghép chúng lại. Với nhiều nhất một công thức ở vế phải, tức là phép tính trực giác LJ của Gentzen, phép suy dẫn thất bại ở bước thứ hai.
:::

::: solution exr:pnd-frege
1. Từ $d \to (b \to a)$, $b$ và $d$, các dòng $d$, $d \to (b \to a)$, $b \to a$, $b$, $a$ là một phép suy dẫn Hilbert với hai bước modus ponens. @thm:pnd-deduction, áp dụng ba lần, cho $\vdash_{\mathrm{H}} (d \to (b \to a)) \to (b \to (d \to a))$. Chứng minh của nó chỉ dùng H1, H2 và modus ponens.
2. Từ $b \to a$, $a \to \bot$ và $b$, hai bước modus ponens cho $a$ rồi $\bot$. Ba lần dùng @thm:pnd-deduction cho $(b \to a) \to ((a \to \bot) \to (b \to \bot))$, đó là tiên đề thứ tư với $\neg$ được đọc là $\cdot \to \bot$. Từ $a$ và $a \to \bot$, một bước cho $\bot$, và hai lần dùng cho $a \to ((a \to \bot) \to \bot)$, tức là $a \to \neg \neg a$.
3. Mỗi tiên đề trong sáu tiên đề đều suy dẫn được trong hệ Hilbert: tiên đề thứ nhất, thứ hai và thứ năm là các thể hiện của H1, H2 và H3, và ba tiên đề còn lại là các phần 1 và 2. Trong một phép suy dẫn với các tiên đề của Frege, hãy thay mỗi dòng tiên đề bằng phép suy dẫn Hilbert của nó, và giữ nguyên các bước modus ponens.
:::

::: solution exr:pnd-glivenko
1. Với khẳng định thứ nhất, giả sử $[\neg \beta]^1$. Từ $[\alpha \to \beta]^2$ và $[\alpha]^3$ được $\beta$ rồi $\bot$; ${\to}\mathrm{I}^3$ cho $\neg \alpha$, và $\neg \neg \alpha$ cho $\bot$. ${\to}\mathrm{I}^2$ cho $\neg (\alpha \to \beta)$, và $\neg \neg (\alpha \to \beta)$ cho $\bot$. Sau đó dùng ${\to}\mathrm{I}^1$. Với khẳng định thứ hai, giả sử $[\neg (\alpha \wedge \beta)]^1$; từ $[\alpha]^2$ và $[\beta]^3$ được $\alpha \wedge \beta$ và $\bot$; ${\to}\mathrm{I}^3$ và $\neg \neg \beta$ cho $\bot$; ${\to}\mathrm{I}^2$ và $\neg \neg \alpha$ cho $\bot$; sau đó dùng ${\to}\mathrm{I}^1$. Với khẳng định thứ ba, ${\to}\mathrm{I}^1$ trên $[\bot]^1$ cho $\bot \to \bot$, tức là $\neg \bot$, và $\neg \neg \bot$ cho $\bot$.
2. Viết $\Gamma^{*} = \{\neg \neg \gamma : \gamma \in \Gamma\}$, và chứng minh khẳng định cho tập các công thức mở của $D$, bằng quy nạp trên $D$. Một lá $\psi$ cho $\neg \neg \psi \vdash_{\mathrm{i}} \neg \neg \psi$. Với ${\to}\mathrm{E}$ và ${\wedge}\mathrm{I}$, dùng phần 1. Với ${\wedge}\mathrm{E}$ và ${\vee}\mathrm{I}$, cùng phương pháp đó cho $\neg \neg (\alpha \wedge \beta) \vdash_{\mathrm{i}} \neg \neg \alpha$ và $\neg \neg \alpha \vdash_{\mathrm{i}} \neg \neg (\alpha \vee \beta)$. Với ${\bot}\mathrm{E}$, khẳng định thứ ba của phần 1 cho $\bot$, và ${\bot}\mathrm{E}$ cho $\neg \neg \psi$. Với ${\to}\mathrm{I}$ có tiền đề $\beta$ và giả thiết được rút bỏ $\alpha$, giả thiết quy nạp cho $\Gamma^{*}, \neg \neg \alpha \vdash_{\mathrm{i}} \neg \neg \beta$, nên $\Gamma^{*} \vdash_{\mathrm{i}} \neg \neg \alpha \to \neg \neg \beta$. Để được $\neg \neg (\alpha \to \beta)$, giả sử $[\neg (\alpha \to \beta)]^1$. Từ $[\beta]^2$, ${\to}\mathrm{I}$ cho $\alpha \to \beta$ và do đó $\bot$, và ${\to}\mathrm{I}^2$ cho $\neg \beta$. Từ $[\neg \alpha]^4$ và $[\alpha]^5$ được $\bot$, rồi $\beta$, rồi $\alpha \to \beta$ bằng ${\to}\mathrm{I}^5$, và $\bot$; ${\to}\mathrm{I}^4$ cho $\neg \neg \alpha$. Khi đó được $\neg \neg \beta$, và cùng với $\neg \beta$ ta được $\bot$; ${\to}\mathrm{I}^1$ kết thúc. Với ${\vee}\mathrm{E}$ trên $\alpha \vee \beta$ với kết luận $\chi$, giả thiết quy nạp cho $\neg \neg (\alpha \vee \beta)$, $\neg \neg \alpha \to \neg \neg \chi$ và $\neg \neg \beta \to \neg \neg \chi$. Giả sử $[\neg \chi]^1$; trong mỗi trường hợp của $[\alpha \vee \beta]^2$, $\alpha$ cho $\neg \neg \alpha$ theo @ex:pnd-negation, rồi $\neg \neg \chi$ và $\bot$; vậy được $\neg (\alpha \vee \beta)$, và $\bot$, và ${\to}\mathrm{I}^1$ cho $\neg \neg \chi$. Với $\mathrm{RAA}$ có giả thiết được rút bỏ $\neg \psi$, giả thiết quy nạp và phần 1 cho $\Gamma^{*}, \neg \neg \neg \psi \vdash_{\mathrm{i}} \bot$, nên $\Gamma^{*} \vdash_{\mathrm{i}} \neg \neg \neg \neg \psi$. Phần 1 của @chk:pnd-classical, cho công thức $\neg \psi$, cho $\neg \neg \psi$.
3. Với $\Gamma = \emptyset$, phần 2 cho: nếu $\vdash \varphi$ thì $\vdash_{\mathrm{i}} \neg \neg \varphi$. Với $p \vee \neg p$ nó cho $\vdash_{\mathrm{i}} \neg \neg (p \vee \neg p)$, cây bên phải của @fig:pnd-raa. @sec:pnd-classical nói rằng bản thân $p \vee \neg p$ không suy dẫn được nếu không có RAA, nên nói chung không thể bỏ hai phép phủ định đi.
:::
