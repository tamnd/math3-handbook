---
title: "Trường hữu hạn cho lý thuyết mã"
source: content/D5-coding-theory/05-finite-fields-coding/index.md
source_hash: "dfbad050"
translator: agent
reviewed_by: ""
---

Một chương trình đọc mã QR nhân các byte với nhau, và mỗi tích lại là một byte. Nó cộng các byte bằng một phép XOR. Vậy nó nhân chúng như thế nào, và làm sao nó chia được? Với 16 khối bốn bit, một đường tròn cho câu trả lời (@fig:ffc-opening).

::: figure fig:ffc-opening {fig=d5-ffc-opening width=0.8}
Mười lăm phần tử khác không của $\mathbb{F}_{16}$ trong @ex:ffld-f16, viết thành các lũy thừa của một phần tử sinh $\alpha$. Phép nhân với $\alpha^k$ quay đường tròn đi $k$ bước. Các cung cho thấy $\alpha^2 \cdot \alpha^4 = \alpha^6$ và $\alpha^{10} \cdot \alpha^9 = \alpha^{19} = \alpha^4$.
:::

Trên đường tròn, một tích là một tổng các số mũ, nên hai bảng thay thế cho phép nhân. Chương này gom lại các sự kiện về trường hữu hạn mà các chương sau cần, cùng một gói chương trình tính toán với chúng.

## Mục tiêu

Sau chương này, bạn có thể:

- nhân, chia và cộng trong một trường hữu hạn bằng bảng lôgarit và bảng lôgarit Zech;
- kiểm tra một đa thức có nguyên thủy hay không, và đếm các đa thức nguyên thủy;
- phân tích $x^n - 1$ thành nhân tử trên $\mathbb{F}_q$ từ các lớp kề chia đường tròn của $q$ modulo $n$;
- viết mọi phiếm hàm tuyến tính trên $\mathbb{F}_{q^m}$ qua vết;
- biến đổi một từ trên một trường hữu hạn, và lấy phép biến đổi ngược;
- chạy thuật toán Euclid, nội suy và tìm nghiệm trên một trường hữu hạn.

## Kiến thức cần có

Từ A5, bạn cần các sự kiện liệt kê trong @sec:ffc-opening, [[field-trace|vết của mở rộng]] (@def:fext-norm-trace, @prop:kumm-norm-product) và [[linear-feedback-shift-register|thanh ghi dịch phản hồi tuyến tính]] (@def:ffld-lfsr). Từ A4, bạn cần phép chia trong $F[x]$ (@thm:pring-division), nghiệm và nhân tử tuyến tính (@thm:pring-roots) và thuật toán Euclid (@prop:ufd-euclid-gcd). Từ A2, bạn cần cơ sở đối ngẫu (@thm:dual-basis) và phép nội suy Lagrange (@prop:dual-lagrange).
