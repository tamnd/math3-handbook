---
title: Notes
---

## History

In 1760 Daniel Bernoulli presented to the Paris Academy a memoir on the deaths from smallpox and on the gain from inoculation [@bacaer2008, Chapter 5, page 25]. Because of delays, it was printed only in 1766 [@bacaer2008, Chapter 6, page 38]. In 1911 Ross wrote his model of malaria with mosquitoes, and he found the threshold of @ex:sirm-ross [@bacaer2008, Chapter 14, pages 85 to 88].

In 1927 Kermack and McKendrick published the model of @sec:sirm-kermack-mckendrick, with rates that depend on the age of an infection [@kermack1927; @bacaer2008, Chapter 18, pages 117 to 119]. They concluded that an epidemic reaches more than a negligible part of the population only if $R_0 > 1$, in our notation [@bacaer2008, Chapter 18, page 118]. Miller derived the final size relation for a wide class of models from the probability of transmission, without its timing [@miller2012].

In 1990 Diekmann, Heesterbeek and Metz defined $R_0$ for a heterogeneous population as the dominant eigenvalue of a positive linear operator, the next-generation operator [@diekmannheesterbeekmetz1990]. In 2002 van den Driessche and Watmough gave the form $\rho(F V^{-1})$ of @sec:sirm-next-generation for models with compartments [@vandendriessche2002]. Wallinga and Lipsitch related the growth rate to $R_0$ through the generation interval [@wallingalipsitch2007]. Hethcote surveyed the classical models and their thresholds, among them the models with births of @sec:sirm-endemic [@hethcote2000].

In 2020 Britton, Ball and Trapman showed with a model of age and activity groups that the immunity that an epidemic leaves can stop the growth below $1 - 1/R_0$ [@brittonballtrapman2020]. Gomes and others fitted models with unequal susceptibility or exposure to the series of deaths in England and Scotland. They recall a warning of McKendrick in 1939 about the assumption of equal susceptibility, and work of Gart in 1968 on unequal susceptibility [@gomes2022].

## What the model leaves out

All models of this chapter are deterministic. They describe a large population, and they say nothing about the first few cases, where chance decides whether an epidemic starts at all. Every person of a group meets every other person with the same chance. The rates do not change with the season or with the behaviour of people during an epidemic. Immunity lasts for good, and the infection does not change. The numbers of @ex:sirm-measles and of @ex:sirm-ross test the size of the results; they are no estimates for a real disease.

## Where it goes

Chapter 5 lets chance decide each infection. When one infected person comes to a large town, an SIR epidemic with $R_0 = 2$ then ends after a few cases with probability about $1/2$, and otherwise it ends near the final size of @prop:sirm-final-equation. Chapter 6 puts the infection on a network, where the number of contacts varies from person to person, as with the activity of @exr:sirm-activity. In P4, Section 8.6 treats branching processes with several types, and Section 8.7 treats $R_0$ and the epidemic of Reed and Frost, the random side of this chapter.

## Further reading

By its title, the book of Diekmann, Heesterbeek and Britton [@diekmannheesterbeekbritton2013] treats mathematical tools for the dynamics of infectious diseases; we did not open it. The survey of Hethcote [@hethcote2000] covers the classical models with their thresholds. Bacaër [@bacaer2008] tells the history of Bernoulli, Ross and Kermack and McKendrick in short chapters, in French.

## Lean

@exr:sirm-lean proves that the final size equation has at most one positive root, in Mathlib [@mathlib2026]. The proof uses `strictConvexOn_exp`, the strict convexity of the exponential function. The existence of the root follows from `intermediate_value_Icc`, and Jensen's inequality of @thm:sirm-heterogeneity is `ConvexOn.map_integral_le`. We know of no statement of the final size equation and no model of an epidemic in Mathlib.
