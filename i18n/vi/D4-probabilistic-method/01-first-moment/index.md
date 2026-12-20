---
title: Phương pháp mômen bậc nhất
source: content/D4-probabilistic-method/01-first-moment/index.md
source_hash: "eaae9bcf"
translator: agent
reviewed_by: ""
---

Bảy đấu thủ thi đấu vòng tròn, và trận nào cũng có người thắng. Liệu kết quả có thể như thế này không: với mọi hai đấu thủ, có một đấu thủ thứ ba đã thắng cả hai người? Khi đó không cặp đấu thủ nào có thể nhận mình là hai người giỏi nhất. @fig:fmm-opening cho thấy một giải đấu như vậy: đấu thủ $i$ thắng $i + 1$, $i + 2$ và $i + 4$ theo modulo 7. Với ba đấu thủ, câu trả lời khó hơn. Có giải đấu nào trong đó mọi ba đấu thủ đều bị một đấu thủ khác thắng không? Schütte đặt câu hỏi này năm 1962. Năm 1963, Erdős chứng minh rằng các giải đấu như vậy tồn tại với mọi $k$, mà không dựng ra giải đấu nào [@erdos1963].

::: figure fig:fmm-opening {fig=d4-fmm-opening width=0.9}
Giải đấu trên các thặng dư modulo 7, trong đó $i$ thắng $j$ khi $j - i$ bằng $1$, $2$ hoặc $4$. (a) Cả 21 trận, mỗi mũi tên đi từ người thắng tới người thua. (b) Ba trong 21 cặp và người thắng chung của chúng: $6$ thắng $0$ và $1$, $0$ thắng $2$ và $4$, và $2$ thắng $3$ và $6$. Mỗi cặp có đúng một người thắng chung.
:::

Lập luận của ông phân định mọi trận đấu bằng cách tung đồng xu cân đối. Một tập cố định gồm $k$ đấu thủ thất bại khi không đấu thủ nào khác thắng cả $k$ người đó. Nếu số tập thất bại kỳ vọng nhỏ hơn 1, thì có một kết quả tung đồng xu không có tập thất bại nào. Đây là phương pháp mômen bậc nhất: tính trung bình của một số đếm, rồi kết luận rằng số đếm đó nhận một giá trị không vượt quá trung bình của nó.

Chương này áp dụng một ý tưởng duy nhất đó cho bảy bài toán: giải đấu, số Ramsey, tô màu siêu đồ thị, cặp tập, tô màu theo danh sách, tập không chứa tổng và đường đi Hamilton. Chương kết thúc với những điều mà trung bình không nhìn thấy.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một số đếm xấu thành tổng các biến chỉ thị, và từ một trung bình nhỏ hơn 1 kết luận rằng có một đối tượng tốt;
- chứng minh rằng các giải đấu có tính chất $S_k$ tồn tại;
- chứng minh $m(k) \ge 2^{k-1}$ và $m(k) < k^2 2^k$, và tìm $m(3)$;
- chứng minh định lý Bollobás về các cặp tập bằng một thứ tự ngẫu nhiên;
- chứng minh rằng $\operatorname{ch}(K_{n,n}) = (1 + o(1)) \log_2 n$;
- chứng minh rằng có một giải đấu có ít nhất $n!/2^{n-1}$ đường đi Hamilton, và giải thích vì sao một trung bình lớn không cho một số đếm dương.

## Kiến thức cần có

Từ D1, bạn cần [[indicator-variable|các biến chỉ thị]] và [[linearity-of-expectation|tính tuyến tính của kỳ vọng]] trên một không gian hữu hạn (@thm:linearity-expectation-finite), hai nguyên lý của [[probabilistic-method|phương pháp xác suất]] (@prop:dp-first-moment) và lát cắt lớn (@prop:large-cut). Bạn cũng cần [[ramsey-number|các số Ramsey]] với cận dưới của Erdős (@thm:erdos-lower-bound, @prop:dp-random-graph), và [[sum-free-set|các tập không chứa tổng]] (@def:sum-free). Từ P1, bạn cần cận hợp (@thm:union-bound), tính tuyến tính trong trường hợp tổng quát (@thm:linearity-expectation) và bất đẳng thức Markov (@thm:markov-inequality). Từ D3, bạn cần [[tournament|các giải đấu]] (@def:dig-tournament), [[transitive-tournament|các giải đấu bắc cầu]] (@def:dig-transitive-tournament, @prop:dig-transitive), định lý Rédei về [[hamiltonian-path|các đường đi Hamilton]] (@thm:dig-redei), [[list-coloring|tô màu theo danh sách]] và [[choice-number|số chọn]] (@thm:lcol-bipartite-not-choosable), [[caro-wei-bound|chặn Caro-Wei]] (@thm:tur-caro-wei) và các số chính phương modulo một số nguyên tố (@prop:srg-squares-mod-p, @exr:srg-minus-one). Ở đây chưa cần P3; nó quay lại ở Chương 7.
