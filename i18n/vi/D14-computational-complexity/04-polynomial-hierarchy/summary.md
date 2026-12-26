---
title: "Tóm tắt"
source: content/D14-computational-complexity/04-polynomial-hierarchy/summary.md
source_hash: "2b889ffb"
translator: agent
reviewed_by: ""
---

- Một tập thuộc $\Sigma_k^p$ nếu tập đó có một cách mô tả với $k$ lượng từ luân phiên trên các từ có độ dài đa thức, bắt đầu bằng $\exists$, và với một phần lõi thuộc $\mathrm{P}$ (@def:phie-hierarchy). Nếu $k \geq 1$, và $\Sigma_k^p \subseteq \Pi_k^p$ hoặc $\Pi_k^p \subseteq \Sigma_k^p$, thì $\mathrm{PH} = \Sigma_k^p$ (@thm:phie-collapse).
- Với $k \geq 1$, tập $\Sigma_k\mathrm{SAT}$ là đầy đủ cho $\Sigma_k^p$ và tập $\Pi_k\mathrm{SAT}$ là đầy đủ cho $\Pi_k^p$ (@thm:phie-sigma-sat). Nếu $\mathrm{PH}$ có một tập đầy đủ, thì hệ phân cấp dừng ở một mức nào đó (@cor:phie-complete-collapse).
- Ta có $\Sigma_{k+1}^p = \mathrm{NP}^{\Sigma_k^p}$ và $\Pi_{k+1}^p = \mathrm{coNP}^{\Sigma_k^p}$ với $k \geq 0$ (@thm:phie-oracle).
- Bài toán EXACT-INDEPENDENT-SET là đầy đủ cho $\mathrm{DP}$ (@prop:phie-exact-independence). Các máy hỏi $\mathrm{NP}$ một số câu hỏi cỡ lôgarit và các máy hỏi $\mathrm{NP}$ song song một số câu hỏi cỡ đa thức quyết định được cùng những tập (@prop:phie-parallel).
- Cho $T$ dựng được theo thời gian và $S(n) \geq \log n$ dựng được theo không gian. Khi đó $\mathrm{ATIME}(T) \subseteq \mathrm{SPACE}(T) \subseteq \mathrm{ATIME}(T^2)$, và $\mathrm{ASPACE}(S)$ là hợp của các lớp $\mathrm{DTIME}(2^{cS})$ (@thm:phie-alternation). Vậy $\mathrm{AP} = \mathrm{PSPACE}$, $\mathrm{AL} = \mathrm{P}$ và $\mathrm{APSPACE} = \mathrm{EXP}$ (@cor:phie-ap).
- Với mọi hằng số $c$, không có máy nào quyết định $\mathrm{SAT}$ trong thời gian $c \, m^{1.2}$ và không gian $c \, m^{0.2}$ (@thm:phie-fortnow).
- Ta có $\mathrm{P}^{\mathrm{TQBF}} = \mathrm{NP}^{\mathrm{TQBF}}$, và $\mathrm{P}^B \neq \mathrm{NP}^B$ với một tập quyết định được $B$ nào đó (@thm:phie-baker-gill-solovay). Vậy một chứng minh tương đối hóa được không thể trả lời câu hỏi $\mathrm{P} = \mathrm{NP}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\alpha(G)$ | số độc lập của đồ thị $G$ | @sec:phie-opening |
| $\Sigma_k^p$, $\Pi_k^p$ | các tập với $k$ lượng từ luân phiên trên các từ có độ dài đa thức và với một phần lõi thuộc $\mathrm{P}$; lượng từ đầu tiên là $\exists$ với $\Sigma_k^p$ và là $\forall$ với $\Pi_k^p$ | @sec:phie-levels |
| $\mathrm{PH}$ | hệ phân cấp đa thức, hợp của các lớp $\Sigma_k^p$ | @sec:phie-levels |
| $\Sigma_k\mathrm{SAT}$, $\Pi_k\mathrm{SAT}$ | các mã của những công thức đúng có $k$ khối lượng từ, lần lượt với $\exists$ đứng đầu và với $\forall$ đứng đầu | @sec:phie-complete |
| $\mathrm{P}^A$, $\mathrm{NP}^A$ | các tập được quyết định trong thời gian đa thức bởi các máy tất định và bởi các máy không tất định với lời sấm $A$ | @sec:phie-oracles |
| $B \leq_T^p A$ | $B$ quy dẫn được về $A$ trong thời gian đa thức nhờ một máy với lời sấm $A$ | @sec:phie-oracles |
| $\Delta_{k+1}^p$ | các tập mà một máy tất định quyết định trong thời gian đa thức với một lời sấm trong $\Sigma_k^p$ | @sec:phie-oracles |
| $\mathrm{DP}$ | các giao của một tập thuộc $\mathrm{NP}$ với một tập thuộc $\mathrm{coNP}$ | @sec:phie-few-questions |
| $\mathrm{P}^{\mathrm{NP}[\log]}$, $\mathrm{P}_{\parallel}^{\mathrm{NP}}$ | các tập được quyết định trong thời gian đa thức với $O(\log n)$ câu hỏi gửi tới $\mathrm{NP}$, và với các câu hỏi song song gửi tới $\mathrm{NP}$ | @sec:phie-few-questions |
| $\mathrm{ATIME}(T)$, $\mathrm{ASPACE}(S)$ | các tập mà một máy luân phiên quyết định trong thời gian $O(T)$ và trong không gian $O(S)$ | @sec:phie-alternation |
| $\mathrm{AP}$, $\mathrm{AL}$, $\mathrm{APSPACE}$ | thời gian đa thức, không gian lôgarit và không gian đa thức trên các máy luân phiên | @sec:phie-alternation |
| $L_B$ | các từ $1^n$ sao cho $B$ chứa một từ có độ dài $n$ | @sec:phie-two-oracles |
