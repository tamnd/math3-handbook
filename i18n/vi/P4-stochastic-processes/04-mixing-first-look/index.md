---
title: Bước đầu về sự trộn
source: content/P4-stochastic-processes/04-mixing-first-look/index.md
source_hash: "c550e1a1"
translator: agent
reviewed_by: ""
---

Một bộ bài 52 lá mới mua được xếp theo đúng thứ tự. Một lần xáo bài kiểu riffle để lại nó còn rất xa một bộ bài ngẫu nhiên. Sau vài trăm lần xáo thì không ai phân biệt được nó với một bộ bài ngẫu nhiên. Ở giữa hai mức đó là số lần xáo mà một người chơi bài cần. Định lý hội tụ của P1 nói rằng phân phối của một xích hữu hạn tiến về phân phối dừng của nó với tốc độ hình học, nhưng nó không cho con số này. Chương này tìm những con số như vậy, cho một bộ bài và cho các xích mà các chương trình chạy.

Chương có hai loại công cụ (@fig:mixt-map). Một phép ghép cặp hay một thời điểm đạt phân phối dừng mạnh là một thời điểm ngẫu nhiên do ta dựng, và đuôi của nó chặn khoảng cách đến trạng thái dừng. Khe phổ và độ dẫn là các con số mà ta đọc ra từ ma trận chuyển. Chúng chặn thời gian trộn từ cả hai phía, và một độ dẫn nhỏ chứng minh rằng một xích là chậm.

::: figure fig:mixt-map {fig=p4-mixt-map width=1.0}
Toàn bộ chương trong một sơ đồ. Mỗi hàng có một công cụ, cận mà nó cho, và các xích mà chương áp dụng nó. Các công cụ màu xanh là các thời điểm ngẫu nhiên, còn các công cụ màu cam là các con số của ma trận chuyển. Bất đẳng thức Cheeger nối hai công cụ cuối.
:::

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa thời gian trộn của một xích và tính nó cho một xích nhỏ;
- chặn thời gian trộn bằng một phép ghép cặp;
- chứng minh rằng một thời điểm ngẫu nhiên là một thời điểm đạt phân phối dừng mạnh, và chặn thời gian trộn bằng đuôi của nó;
- nói cần bao nhiêu lần xáo bài kiểu riffle để trộn đều một bộ bài 52 lá, và theo nghĩa nào;
- tìm thời gian hồi phục của một xích khả nghịch và biến nó thành các cận cho thời gian trộn;
- nhận ra một chỗ thắt cổ chai và dùng nó để chứng minh rằng một xích trộn chậm.

## Kiến thức cần có

Từ P1 bạn cần [[total-variation-distance|khoảng cách biến phân toàn phần]], [[coupling|ghép cặp]] và bất đẳng thức ghép cặp (Chương 12). Bạn cũng cần các [[reversible-chain|xích khả nghịch]] và định lý hội tụ cho các xích hữu hạn (Chương 12). Từ P3 bạn cần [[filtration|bộ lọc]] và [[stopping-time|thời điểm dừng]] (Chương 10). Từ A1 bạn cần định lý phổ cho ma trận đối xứng và [[rayleigh-quotient|thương Rayleigh]] (Chương 12). Từ Chương 2 của cuốn sách này bạn cần các phân phối $\mathbb{P}_x$ và các thời điểm chạm.
