---
title: "Trường chia đường tròn và định lý lớn Fermat cho các số nguyên tố chính quy"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/index.md
source_hash: "101d286e"
translator: agent
reviewed_by: ""
---

Ngày 1 tháng 3 năm 1847, Gabriel Lamé báo cho Viện Hàn lâm Khoa học ở Paris rằng ông đã chứng minh định lý lớn Fermat [@lame1847; @oconnor1996fl]. Ý tưởng của ông là phân tích thành nhân tử. Với các căn bậc năm của đơn vị $1, \zeta, \dots, \zeta^4$, số $33 = 2^5 + 1^5$ là tích của năm số $2 + \zeta^i$ trong @fig:cyfd-opening. Nếu năm nhân tử không có gì chung và tích của chúng là một lũy thừa bậc năm thì mỗi nhân tử là một lũy thừa bậc năm, như với các số nguyên thông thường. Joseph Liouville phát biểu sau Lamé, và ông hỏi vì sao bước cuối này đúng với những số như vậy. Nó có đúng không?

::: figure fig:cyfd-opening {fig=t2-cyfd-opening width=0.95}
Năm nhân tử $2 + \zeta^i$ của $33 = 2^5 + 1^5$ trên mặt phẳng, với $\zeta = e^{2\pi i/5}$. Chúng nằm trên đường tròn tâm $2$ bán kính $1$. Nhân tử thực là $3$, và tích của bốn nhân tử kia là $11$.
:::

Bước này đúng với một số số mũ và sai với những số mũ khác, và số mũ $23$ là số mũ đầu tiên mà tính phân tích duy nhất không còn. Trong chương này, ta đi theo câu hỏi đó tới định lý của Kummer. Ta xác định vành các số nguyên của $\mathbb{Q}(\zeta_n)$, sự phân rã của mọi số nguyên tố trong nó, và một quy tắc cho các phần tử khả nghịch của nó, mà trong chương này ta gọi tắt là đơn vị. Sau đó ta chứng minh rằng $x^p + y^p = z^p$ không có nghiệm nào với $p \nmid xyz$ khi $p$ là một số nguyên tố chính quy, và rằng số mũ $3$ hoàn toàn không có nghiệm. Các mục cuối cho thấy người ta tìm các số nguyên tố không chính quy như thế nào, các tổng Jacobi đếm các điểm trên một đường cong bậc ba ra sao, và lý thuyết đi tới đâu sau Kummer.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng $\mathbb{Z}[\zeta_n]$ là vành các số nguyên của $\mathbb{Q}(\zeta_n)$, và tính biệt thức của trường này;
- tìm $e$, $f$ và $g$ cho mọi số nguyên tố trong $\mathbb{Q}(\zeta_n)$, kể cả các số nguyên tố chia hết $n$;
- viết mỗi đơn vị của $\mathbb{Z}[\zeta_p]$ thành một lũy thừa của $\zeta_p$ nhân một đơn vị thực;
- chứng tỏ rằng $\mathbb{Z}[\zeta_3]$ và $\mathbb{Z}[\zeta_5]$ có tính phân tích duy nhất còn $\mathbb{Z}[\zeta_{23}]$ thì không;
- chứng minh trường hợp thứ nhất của định lý lớn Fermat cho một số nguyên tố chính quy, và toàn bộ định lý cho số mũ $3$;
- tìm các số nguyên tố không chính quy tới một chặn từ các số Bernoulli modulo $p$;
- tính các tổng Jacobi, và đếm các điểm của $x^3 + y^3 = 1$ trên $\mathbb{F}_p$.

## Kiến thức cần có

Bạn cần các Chương 1 đến 4 của tập này. Từ Chương 1, ta dùng [[ring-of-integers|vành các số nguyên]] và định lý Kronecker về các liên hợp, và từ Chương 2 là biệt thức và trường hợp thành của hai trường. Từ Chương 3, ta dùng [[norm-of-ideal|chuẩn của iđêan]] và tính phân tích duy nhất, và từ Chương 4 là các số $e$, $f$, $g$ và [[frobenius-element|phần tử Frobenius]]. Từ A5, bạn cần các [[cyclotomic-field|trường chia đường tròn]] và nhóm Galois của chúng, cùng với các [[gauss-period|chu kỳ Gauss]] (Chương 7). Từ A4, bạn cần các [[euclidean-domain|miền Euclid]] (Chương 4), từ A7 là [[ideal-class-group|nhóm lớp iđêan]] (Chương 10), và từ T1 là các tổng Gauss. Mục 8 dùng các số Bernoulli của N5.

Trong chương này $\zeta_n = e^{2\pi i/n}$, và $\sigma_a$ là tự đẳng cấu của $\mathbb{Q}(\zeta_n)$ với $\sigma_a(\zeta_n) = \zeta_n^a$. Chữ $p$ là một số nguyên tố. Từ Mục 4 trở đi nó lẻ, và khi đó ta viết $\zeta$ thay cho $\zeta_p$ và $\lambda$ thay cho $1 - \zeta$. Liên hợp phức của $x$ là $\bar x$.
