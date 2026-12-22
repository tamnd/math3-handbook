---
title: "Mã Hamming và mã Golay"
source: content/D5-coding-theory/03-hamming-golay/index.md
source_hash: "2a22c2f4"
translator: agent
reviewed_by: ""
---

Vẽ ba đường tròn chồng lên nhau, và viết bốn bit dữ liệu vào bốn chỗ mà các đường tròn gặp nhau. Sau đó viết một bit kiểm tra vào phần còn trống của mỗi đường tròn, sao cho mỗi đường tròn chứa một số chẵn chữ số 1. Đây là mã Hamming $[7, 4]$ của A1. Nếu một bit trong bảy bit thay đổi, một số đường tròn trở thành lẻ, và chúng chỉ ra bit bị sai (@fig:hgol-opening).

::: figure fig:hgol-opening {fig=d5-hgol-opening width=0.8}
Mã $[7, 4]$ trong ba đường tròn, với các vị trí ghi bằng chữ nhỏ. Từ được vẽ là $y = 0110111$. Các đường tròn của các phép kiểm tra 1 và 4 chứa một số lẻ chữ số 1, còn đường tròn của phép kiểm tra 2 chứa một số chẵn. Chỉ có vị trí 5 nằm trong hai đường tròn lẻ và nằm ngoài đường tròn thứ ba.
:::

Ba câu trả lời, lẻ hoặc chẵn, có $2^3 = 8$ tổ hợp, mỗi tổ hợp ứng với một trong 8 trường hợp: không có lỗi, hoặc có một lỗi ở một trong 7 vị trí. Chương này tìm mọi mã có tính chất đó. Có hai họ, các mã tầm thường và các mã Hamming, cùng hai ngoại lệ mà M. J. E. Golay công bố năm 1949. Hai ngoại lệ này sửa ba lỗi trong 23 bit, và hai lỗi trong 11 chữ cái của một bảng chữ cái tam phân.

## Mục tiêu

Sau chương này, bạn có thể:

- nói một mã hoàn hảo là gì, và kiểm tra phép đếm mà nó đòi hỏi;
- dựng mã Hamming trên một trường hữu hạn bất kỳ, và giải mã nó mà không cần bảng;
- mở rộng, đục lỗ và rút ngắn một mã, và nói điều gì xảy ra với $n$, $k$ và $d$;
- mô tả mã đối ngẫu của một mã Hamming, trong đó mọi từ khác không có cùng trọng số;
- dựng hai mã Golay mở rộng từ các bình phương modulo 11 và modulo 5, và chứng minh khoảng cách tối thiểu của chúng;
- phát biểu các mã hoàn hảo có thể có những bộ tham số nào, và định lý còn để ngỏ điều gì.

## Kiến thức cần có

Từ Chương 1, bạn cần @def:chan-min-distance, @thm:chan-correct-detect và @thm:chan-ball-volume. Từ Chương 2, bạn cần [[generator-matrix|ma trận sinh]], [[parity-check-matrix|ma trận kiểm tra chẵn lẻ]] và các cột của nó (@thm:lcod-columns), mã đối ngẫu (@thm:lcod-dual-dimension), [[self-dual-code|mã tự đối ngẫu]] cùng với @prop:lcod-even-weights, và [[syndrome|hội chứng]].

Từ A1, bạn cần mã Hamming (@eq:hamming-matrix, @alg:hamming). Từ A5, bạn cần trường có $q$ phần tử (@thm:ffld-existence). Trong chương này, mỗi khi $\mathbb{F}_q$ xuất hiện thì $q$ là một lũy thừa của một số nguyên tố, và các chương trình dùng các trường nguyên tố.
