---
title: "Sự phân nhánh và định lý Kummer-Dedekind"
source: content/T2-algebraic-number-theory/04-ramification/index.md
source_hash: "ca0a9871"
translator: agent
reviewed_by: ""
---

Với những số nguyên tố $p$ nào thì phương trình đồng dư $x^2 \equiv -5 \pmod p$ có nghiệm? Với $3$, $7$, $23$, $29$ và $41$ nó có nghiệm, còn với $11$, $13$, $17$, $19$, $31$ và $37$ nó vô nghiệm. Trong @fig:ramk-opening các số nguyên tố dưới $100$ đứng trong các cột ứng với thặng dư cuối cùng của chúng modulo $20$. Hai loại số nguyên tố không bao giờ chung một cột. Vậy số nguyên tố $p$ đi vào câu trả lời chỉ qua thặng dư của nó modulo $20$, và một bảng hữu hạn thay cho vô hạn câu hỏi. Vì sao số $20$ biết câu trả lời?

::: figure fig:ramk-opening {fig=t2-ramk-opening width=0.95}
Các số nguyên tố dưới $100$ và nguyên tố cùng nhau với $20$, mỗi số trong cột ứng với thặng dư của nó modulo $20$. Một điểm đặc là một số nguyên tố $p$ mà $x^2 \equiv -5 \pmod p$ có nghiệm, còn một điểm rỗng là một số nguyên tố mà phương trình vô nghiệm. Mỗi cột chỉ có một loại.
:::

Câu hỏi này là về các iđêan. Phương trình đồng dư có nghiệm khi và chỉ khi iđêan $(p)$ của $\mathbb{Z}[\sqrt{-5}]$ là tích của hai nguyên tố. Chương này tìm các nhân tử của $(p)$ trong vành $\mathcal{O}_K$ của một trường số $K$ bất kỳ. Một đa thức modulo $p$ cho các nhân tử đó, và biệt thức $d_K$ cho biết với $p$ nào thì một nhân tử bị lặp lại. Nếu $K$ là một mở rộng Galois của $\mathbb{Q}$ thì hầu hết mọi $p$ còn có một phần tử của nhóm Galois, phần tử Frobenius của nó, với cấp bằng bậc của các trường thặng dư. Ở cuối chương, phần tử này giải thích bảng modulo $20$, và nó chứng minh luật thuận nghịch bậc hai.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các nguyên tố của $\mathcal{O}_K$ trên một số nguyên tố $p$ từ các nhân tử của một đa thức modulo $p$, cùng với chỉ số phân nhánh và bậc thặng dư của chúng;
- dùng tiêu chuẩn Dedekind để quyết định $p$ có chia hết chỉ số của một số nguyên hay không, và chứng tỏ một trường không có cơ sở nguyên lũy thừa;
- nói những số nguyên tố nào phân nhánh trong $K$, từ biệt thức, và chúng phân nhánh mạnh đến đâu, từ iđêan sai phân;
- mô tả tác động của một nhóm Galois trên các nguyên tố trên $p$ bằng nhóm phân rã và nhóm quán tính;
- tính các phần tử Frobenius trong các trường chia đường tròn và trong trường phân rã của một đa thức bậc ba;
- chứng minh luật thuận nghịch bậc hai từ tác động của một phần tử Frobenius trên một trường con bậc hai;
- dự đoán mỗi dạng phân rã xuất hiện thường xuyên đến đâu, và nói khi nào một đồng dư của $p$ quyết định dạng đó.

## Kiến thức cần có

Từ tập này bạn cần [[ring-of-integers|vành các số nguyên]] và một [[integral-basis|cơ sở nguyên]] (Chương 1), biệt thức $d_K$ và [[index-of-algebraic-integer|chỉ số]] của một số nguyên (Chương 2), và chuẩn của một iđêan (Chương 3). Từ A7 bạn cần [[dedekind-domain|các miền Dedekind]], các định giá $v_{\mathfrak{p}}$ và [[discrete-valuation-ring|các vành định giá rời rạc]] (Chương 10), cùng với [[ring-localization|địa phương hóa]] (Chương 2). Từ A5 bạn cần [[galois-group|nhóm Galois]] của một mở rộng (Chương 6), [[finite-field|các trường hữu hạn]] với [[frobenius-automorphism|tự đẳng cấu Frobenius]] của chúng (Chương 5) và [[cyclotomic-field|các trường chia đường tròn]] (Chương 7). Từ T1 bạn cần [[legendre-symbol|ký hiệu Legendre]]. Một số chứng minh còn dùng định lý Cauchy và bổ đề Burnside từ A3, và từ A4 dùng định lý phần dư Trung Hoa và các môđun trên một miền iđêan chính.

Trong chương này $\sigma$ và $\tau$ là các phần tử của một nhóm Galois. Một nguyên tố của $K$ là một iđêan nguyên tố khác không của $\mathcal{O}_K$, còn “số nguyên tố” luôn chỉ một số nguyên tố thông thường.
