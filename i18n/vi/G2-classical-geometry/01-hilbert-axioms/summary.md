---
title: Tóm tắt
source: content/G2-classical-geometry/01-hilbert-axioms/summary.md
source_hash: "dedfd799"
translator: agent
reviewed_by: ""
---

- Các định đề của Euclid đúng trong mặt phẳng hữu tỉ, nơi hai đường tròn trong mệnh đề đầu tiên của ông không gặp nhau (@ex:hax-rational-plane). Tiên đề Playfair nói rằng qua một điểm nằm ngoài một đường thẳng có nhiều nhất một đường song song (@def:hax-playfair).
- Một hình học liên thuộc có các điểm và các đường thẳng với các tiên đề I1 đến I3 (@def:hax-incidence-geometry), và một mô hình là một cấu trúc trong đó các tiên đề đúng (@def:hax-model). Mặt phẳng Fano không có đường song song (@prop:hax-fano-no-parallels), nên tiên đề Playfair không suy ra được từ I1 đến I3 (@prop:hax-parallels-independent).
- Các tiên đề thứ tự B1 đến B4 và tiên đề Pasch (@def:hax-betweenness, @def:hax-pasch) cho sự chia mặt phẳng: mỗi đường thẳng chia mặt phẳng thành hai phía (@thm:hax-plane-separation). Một tia từ đỉnh đi vào miền trong của một góc gặp đoạn thẳng đối diện (@thm:hax-crossbar).
- Các tiên đề về sự bằng nhau C1 đến C6 kết thúc bằng c.g.c (@def:hax-congruence), và một mặt phẳng Hilbert thỏa các tiên đề liên thuộc, thứ tự và sự bằng nhau (@def:hax-hilbert-plane). Trong một mặt phẳng Hilbert, hai góc ở đáy của một tam giác cân bằng nhau, g.c.g và c.c.c đúng, và một góc ngoài lớn hơn mỗi góc trong không kề với nó (@thm:hax-isosceles, @thm:hax-asa, @thm:hax-sss, @thm:hax-exterior-angle).
- Với tiên đề Archimedes (@def:hax-archimedes), tổng các góc của mỗi tam giác nhiều nhất là $180$ (@thm:hax-saccheri-legendre). Tiên đề Playfair đúng khi và chỉ khi tổng các góc là $180$, khi và chỉ khi có một hình chữ nhật, và khi và chỉ khi có hai tam giác đồng dạng mà không bằng nhau (@thm:hax-parallel-equivalents).
- Mặt phẳng Descartes là một mặt phẳng Hilbert có tiên đề Playfair (@thm:hax-cartesian-model), và với tiên đề Archimedes và tiên đề đầy đủ, nó là mô hình duy nhất (@thm:hax-categorical). Mặt phẳng hữu tỉ không phải là một mặt phẳng Hilbert (@ex:hax-rational-not-hilbert), và mặt phẳng taxi cho thấy c.g.c độc lập (@prop:hax-taxicab-sas).
- Mặt phẳng trên một trường hữu hạn có $q$ phần tử là một mặt phẳng afin hữu hạn có $q^2$ điểm (@prop:hax-plane-over-field). Mỗi mặt phẳng afin hữu hạn có một cấp $n$, với $n$ điểm trên mỗi đường thẳng và tổng cộng $n^2$ điểm (@prop:hax-finite-affine-counts). @alg:hax-check-axioms kiểm tra các tiên đề của một cấu trúc hữu hạn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\ell \parallel m$ | các đường thẳng $\ell$ và $m$ song song | @sec:hax-incidence |
| $\angle BAC$ | góc có đỉnh $A$ và các tia $AB$ và $AC$ | @sec:hax-betweenness |
| $AB \cong CD$ | hai đoạn thẳng, hai góc hoặc hai tam giác bằng nhau | @sec:hax-congruence |
| $d_T(P, Q)$ | khoảng cách taxi của các điểm $P$ và $Q$ | @sec:hax-cartesian |
