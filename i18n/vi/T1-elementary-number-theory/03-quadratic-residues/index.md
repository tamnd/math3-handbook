---
title: Thặng dư bậc hai và ký hiệu Legendre
source: content/T1-elementary-number-theory/03-quadratic-residues/index.md
source_hash: "b33b7cdc"
translator: agent
reviewed_by: ""
---

Hãy bình phương các số $1, 2, \dots, 12$ modulo 13. Kết quả là $1, 4, 9, 3, 12, 10, 10, 12, 3, 9, 4, 1$. Chỉ có sáu lớp xuất hiện, 1, 3, 4, 9, 10 và 12, và mỗi lớp xuất hiện hai lần, vì $x$ và $13 - x$ có cùng bình phương. @fig:qres-opening vẽ ánh xạ bình phương bằng các mũi tên. Sáu lớp được chạm tới là các thặng dư bậc hai modulo 13, và sáu lớp bị bỏ qua là các phi thặng dư.

::: figure fig:qres-opening {fig=t1-qres-opening width=0.5}
Các bình phương modulo 13. Một mũi tên đi từ mỗi $x$ trên đường tròn ngoài tới $x^2 \bmod 13$ trên đường tròn trong. Sáu thặng dư 1, 3, 4, 9, 10 và 12 (màu cam) mỗi số nhận hai mũi tên, và sáu lớp còn lại không nhận mũi tên nào.
:::

Những lớp nào là số chính phương modulo một số nguyên tố $p$? Một bảng bình phương trả lời câu hỏi này cho từng $p$ một, với $p$ phép nhân. Chương này đưa ra những câu trả lời tốt hơn. Tiêu chuẩn Euler quyết định $a$ có là số chính phương hay không chỉ với một lũy thừa, $a^{(p-1)/2}$, và ký hiệu Legendre viết câu trả lời dưới dạng $\pm 1$. Sau đó ta tìm các số nguyên tố mà $-1$ và $2$ là số chính phương modulo chúng, nhờ bổ đề Gauss. Với những sự kiện này, ta chứng minh rằng có vô hạn số nguyên tố trong một số cấp số cộng.

Biết rằng một căn bậc hai tồn tại không giống với việc tìm ra nó. Với $p \equiv 3 \pmod 4$, một lũy thừa cho ra căn, và với các số nguyên tố khác thì thuật toán Tonelli-Shanks làm việc đó. Sau đó ta giải các phương trình đồng dư bậc hai modulo một $n$ bất kỳ, và kết thúc bằng các tổng của ký hiệu Legendre. Chúng đếm các điểm trên một đường tròn modulo $p$ và chặn phi thặng dư nhỏ nhất. Chương 4 tiếp tục với luật thuận nghịch bậc hai, luật liên hệ hai câu hỏi “$p$ có là số chính phương modulo $q$ không?” và “$q$ có là số chính phương modulo $p$ không?”.

## Mục tiêu

Sau chương này, bạn có thể:

- liệt kê các thặng dư bậc hai modulo một số nguyên tố, và dùng các quy tắc cho tích của chúng;
- tính một ký hiệu Legendre bằng tiêu chuẩn Euler và bằng bổ đề Gauss;
- xác định các số nguyên tố mà $-1$, $2$ và $-2$ là số chính phương modulo chúng, và dùng điều này để tìm vô hạn số nguyên tố trong một cấp số cộng;
- tính một căn bậc hai modulo một số nguyên tố bằng thuật toán Tonelli-Shanks;
- đếm số nghiệm của một phương trình đồng dư bậc hai modulo một $n$ bất kỳ;
- tính các tổng đơn giản của ký hiệu Legendre, và chặn phi thặng dư nhỏ nhất.

## Kiến thức cần có

Từ Chương 1, bạn cần [[unit-mod-n|các phần tử khả nghịch modulo n]], [[lagrange-root-bound|định lý Lagrange về số nghiệm]] của một phương trình đồng dư đa thức, [[wilson-theorem|định lý Wilson]], [[hensel-lifting|nâng nghiệm Hensel]], phép đếm nghiệm của @prop:zn-root-count và [[modular-exponentiation|bình phương lặp]]. Từ Chương 2, bạn cần [[multiplicative-order|cấp]], [[primitive-root|căn nguyên thủy]] và các phần tử khả nghịch modulo $2^k$ (@prop:ord-two-power). Từ F1, Chương 9, bạn cần [[fermat-little-theorem|định lý Fermat nhỏ]] và [[chinese-remainder-theorem|định lý phần dư Trung Hoa]].
