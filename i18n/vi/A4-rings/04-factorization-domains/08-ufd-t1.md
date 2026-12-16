---
title: Tổng của hai bình phương trong T1
source: content/A4-rings/04-factorization-domains/08-ufd-t1.md
source_hash: "c66142f2"
translator: agent
reviewed_by: ""
---

## Tổng của hai bình phương trong T1 {#sec:ufd-t1-link link=T1}

Mục này nối chương với tập sách về lý thuyết số, và phần còn lại của cuốn sách không phụ thuộc vào nó. T1, Chương 6 chứng minh định lý hai bình phương hai lần. Chứng minh thứ nhất của nó (@thm:sqs-two-squares-prime) dùng bổ đề Thue và nguyên lý chuồng bồ câu, và không bao giờ rời khỏi $\mathbb{Z}$. Chứng minh thứ hai làm việc với các [[gaussian-integer|số nguyên Gauss]] như những con số: nó chia có dư, chạy thuật toán Euclid, và chứng minh bổ đề Euclid cho các [[gaussian-prime|số nguyên tố Gauss]] một cách trực tiếp. Sau đó nó liệt kê các số nguyên tố Gauss (@thm:sqs-gaussian-primes).

Trong T1, một số nguyên tố Gauss là một phần tử khác không và không khả nghịch mà các ước duy nhất của nó là các phần tử khả nghịch và các phần tử liên kết, nên nó là một phần tử bất khả quy theo ngôn ngữ của @def:ufd-irreducible. T1 phải chứng minh bổ đề Euclid cho các số này trước khi có thể phân tích duy nhất. Ở đây cùng bước đó là một định lý tổng quát: trong một PID mọi phần tử bất khả quy đều nguyên tố (@prop:ufd-pid-irreducible-maximal), và thuật toán Euclid chỉ cần để chứng minh rằng $\mathbb{Z}[i]$ là một PID.

Hai chứng minh của danh sách các số nguyên tố Gauss khác nhau ở một điểm. T1 chỉ ra rằng một số nguyên tố $q \equiv 3 \pmod 4$ vẫn nguyên tố vì $q$ không phải là tổng của hai bình phương. Chương này chỉ ra điều đó bằng iđêan: $\mathbb{Z}[i]/(q) \cong \mathbb{F}_q[x]/(x^2 + 1)$ là một trường, vì $x^2 + 1$ không có nghiệm modulo $q$ (@prop:ufd-gaussian-mod-p). Thương có $q^2$ phần tử, đó là trường $\mathbb{F}_{q^2}$. Với một số nguyên tố $p \equiv 1 \pmod 4$, thương là $\mathbb{F}_p \times \mathbb{F}_p$, theo định lý phần dư Trung Hoa của Chương 7, và với $p = 2$ nó có một phần tử lũy linh, như trong @ex:rquo-f2-not-field. Ba loại thương này là ba loại số nguyên tố trong @fig:ufd-split-inert. Cùng khuôn mẫu đó đúng trong mọi vành các số nguyên đại số, và T2 phát triển nó.
