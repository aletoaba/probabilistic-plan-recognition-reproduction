(define (domain logistics)
  (:requirements :strips :action-costs)

  (:predicates
    (observed_obs1)
    (observed_obs2)
    (at ?obj ?loc)
    (in ?pkg ?truck)
  )

  

(:functions
    (total-cost)
)

(:action load
    :parameters (?pkg ?truck ?loc)
    :precondition (and
      (at ?pkg ?loc)
      (at ?truck ?loc)
    )
    :effect (and
      (in ?pkg ?truck)
      (not (at ?pkg ?loc))
        (increase (total-cost) 1)
    )
  )

  (:action unload
    :parameters (?pkg ?truck ?loc)
    :precondition (and
      (in ?pkg ?truck)
      (at ?truck ?loc)
    )
    :effect (and
      (at ?pkg ?loc)
      (not (in ?pkg ?truck))
        (increase (total-cost) 1)
    )
  )

  (:action drive
    :parameters (?truck ?from ?to)
    :precondition (at ?truck ?from)
    :effect (and
      (at ?truck ?to)
      (not (at ?truck ?from))
        (increase (total-cost) 1)
    )
  )
)